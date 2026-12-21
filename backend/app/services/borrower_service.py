"""Borrower rules (PT §7.1, RN-02, RN-20).

Every public method returns the pair (Borrower, Person): the response nests the person, but
the Borrower model only stores person_id, and fetching the person is this service's job.
"""

from dataclasses import replace

from app.core.exceptions import BusinessRuleError, DuplicateError, NotFoundError
from app.core.pagination import PageSlice
from app.enums.borrowers import BorrowerType
from app.enums.catalogs import CatalogType
from app.filters.borrower_filters import BorrowerQuery
from app.models.borrower import Borrower
from app.models.person import Person
from app.repositories.borrower_repository import BorrowerRepository
from app.schemas.borrower_schemas import BorrowerCreate, BorrowerUpdate
from app.services.catalog_service import CatalogService
from app.services.person_service import PersonService

type BorrowerWithPerson = tuple[Borrower, Person]


class BorrowerService:
    def __init__(
        self,
        repository: BorrowerRepository,
        person_service: PersonService,
        catalog_service: CatalogService,
    ) -> None:
        # Other modules are reached through their SERVICES, not their repositories: that way
        # their rules (404 messages, partial update…) are reused instead of copied.
        self._repository = repository
        self._person_service = person_service
        self._catalog_service = catalog_service

    # ------------------------------------------------------------------------------- reads
    def get(self, borrower_id: int) -> BorrowerWithPerson:
        # The loan service will call this to check RN-02 (an inactive borrower cannot borrow).
        borrower = self._repository.get(borrower_id)
        if borrower is None:
            raise NotFoundError("prestatario", borrower_id)
        return borrower, self._person_service.get(borrower.person_id)

    def list(self, query: BorrowerQuery) -> PageSlice[BorrowerWithPerson]:
        # The name is the PERSON's: ask the person service which people match, and let the
        # repository combine that with the institutional ID (one search box, two entities).
        person_ids = self._person_service.ids_matching_name(query.text) if query.text else set()
        page = self._repository.list(query, person_ids=person_ids)
        # Only the rows of THIS page are enriched with their person.
        return page.with_items([(b, self._person_service.get(b.person_id)) for b in page.items])

    # ------------------------------------------------------------------------------ writes
    def create(self, data: BorrowerCreate) -> BorrowerWithPerson:
        # 1. EVERY check first. Nothing is stored until all of them pass; otherwise a failure
        #    in step 2 could leave an orphan person behind (no transactions in memory).
        self._ensure_institutional_id_free(data.institutional_id)
        self._ensure_program_exists(data.program_id)
        # (staff + program is already rejected by BorrowerCreate: it needs no stored data.)

        # 2. Only now write: the person first, because the borrower needs its id.
        person = self._person_service.create(data.person)
        borrower = Borrower(person_id=person.id, **data.model_dump(exclude={"person"}))
        return self._repository.add(borrower), person

    def update(self, borrower_id: int, data: BorrowerUpdate) -> BorrowerWithPerson:
        current, person = self.get(borrower_id)  # 404 for free

        # Only what the client sent, and without the nested person (handled below).
        changes = data.model_dump(exclude_unset=True, exclude={"person"})
        # The FINAL version: changes applied over the stored values. Rules are checked against
        # it, because a PATCH may send `type` without `program_id` or the other way around.
        target = replace(current, **changes)

        # 1. Checks, only for what actually changes (sending your own id again is fine).
        if target.institutional_id != current.institutional_id:
            self._ensure_institutional_id_free(target.institutional_id)
        if target.program_id != current.program_id:
            self._ensure_program_exists(target.program_id)
        if target.type is BorrowerType.STAFF and target.program_id is not None:
            raise BusinessRuleError(
                "El personal administrativo no tiene programa educativo",
                details={"type": target.type, "program_id": target.program_id},
            )

        # 2. Writes. The person goes FIRST: its email check (409) is the only check left that
        #    can fail, so if it does, nothing has been written yet. active=False arrives here
        #    like any other field: deactivating IS an update; borrowers are never deleted (RN-20).
        if data.person is not None:
            person = self._person_service.update(person.id, data.person)
        updated = self._repository.update(target)
        if updated is None:
            raise NotFoundError("prestatario", borrower_id)
        return updated, person

    # ----------------------------------------------------------------------------- helpers
    # Private (leading underscore): shared by create and update so each rule is written once.
    def _ensure_institutional_id_free(self, institutional_id: str) -> None:
        if self._repository.find_by_institutional_id(institutional_id) is not None:
            raise DuplicateError(
                f"Ya existe un prestatario con la matrícula {institutional_id}",
                field="institutional_id",
                value=institutional_id,
            )

    def _ensure_program_exists(self, program_id: int | None) -> None:
        # No program is valid (staff, or not assigned yet). If there is one, the catalog
        # service raises NotFoundError when it is missing and ConflictError when it was
        # deactivated (RN-20: no new references to inactive entries).
        if program_id is not None:
            self._catalog_service.get_active(CatalogType.PROGRAMS, program_id)
