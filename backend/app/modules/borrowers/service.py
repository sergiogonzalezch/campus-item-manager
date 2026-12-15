# ================================================================================================
# FILE: app/modules/borrowers/service.py        YOUR STEP 2 of 2
# LAYER: Service   ·   PHASE: 1  (changes in: F2 (filters and pagination in list))
# ------------------------------------------------------------------------------------------------
# WHAT IT RETURNS: the pair (Borrower, Person)
#   The response shows the borrower WITH its person, but Borrower only stores person_id. The
#   service knows how to fetch the person, so every public method returns BorrowerWithPerson
#   = tuple[Borrower, Person] and the router turns it into JSON. The router never calls
#   PersonService itself (one service per route).
#
# DEPENDENCIES (all injected, see api/dependencies.py)
#   - BorrowerRepository   its own data
#   - PersonService        create/read/update the person (reuse its rules, do not touch the
#                          person repository directly)
#   - CatalogService       check that program_id exists (CatalogType.PROGRAMS -> 404)
#
# ORDER MATTERS IN create (no half-saved data)
#   Run EVERY check before writing anything. If you create the person first and then discover
#   the institutional_id is duplicated, an orphan person stays stored.
#
# ERRORS
#   - Borrower missing          -> NotFoundError("prestatario", id)                 404
#   - institutional_id taken    -> ConflictError("Ya existe un prestatario con la matrícula X") 409
#   - program_id missing        -> catalog_service.get raises NotFoundError for you 404
#   - staff with a program      -> BusinessRuleError(...)                           422
#     (BorrowerCreate already rejects it; in update you must check it against the stored type)
#
# WHEN YOU FINISH
#   Delete the TODOs, the NotImplementedError lines and the noqa; reduce this header to a
#   one-line docstring; run `uv run ruff format . && uv run ruff check . && uv run mypy app`.
#   Then try every route in /docs (POST, GET list, GET id, PATCH, PATCH active=false).
#
# REFERENCES
#   RN-02 (inactive borrowers cannot borrow: the LOAN service checks it with get())
#   Workbook S6 L3 and L4 · diagrams CL-6, FL-1
# ================================================================================================

from dataclasses import replace  # noqa: F401  (used in TODO 9)

from app.core.exceptions import BusinessRuleError, ConflictError, NotFoundError  # noqa: F401
from app.modules.borrowers.enums import BorrowerType  # noqa: F401  (used in TODO 9)
from app.modules.borrowers.models import Borrower
from app.modules.borrowers.repository import BorrowerRepository
from app.modules.borrowers.schemas import BorrowerCreate, BorrowerUpdate
from app.modules.catalogs.enums import CatalogType  # noqa: F401  (used in TODO 6)
from app.modules.catalogs.service import CatalogService
from app.modules.people.models import Person
from app.modules.people.service import PersonService

type BorrowerWithPerson = tuple[Borrower, Person]


class BorrowerService:
    def __init__(
        self,
        repository: BorrowerRepository,
        person_service: PersonService,
        catalog_service: CatalogService,
    ) -> None:
        # TODO 1 · Store the three dependencies.
        raise NotImplementedError

    def get(self, borrower_id: int) -> BorrowerWithPerson:
        # TODO 2 · Repository get -> None -> NotFoundError("prestatario", borrower_id).
        # TODO 3 · Fetch its person with the person service and return (borrower, person).
        raise NotImplementedError

    def list(self) -> list[BorrowerWithPerson]:
        # TODO 4 · For each borrower in the repository's list, pair it with its person.
        #   A list comprehension fits in one line. (F2 adds filters and pagination here.)
        raise NotImplementedError

    def create(self, data: BorrowerCreate) -> BorrowerWithPerson:
        # TODO 5 · Check: institutional_id not taken (find_by_institutional_id) -> ConflictError.
        # TODO 6 · Check: if program_id was sent, it exists (catalog service get, PROGRAMS).
        # TODO 7 · Only now write: create the person, then build the Borrower with
        #   person_id=person.id and the other fields from data (NOT data.person), add it, and
        #   return (borrower, person).
        #   Hint: data.model_dump(exclude={"person"}) gives the borrower fields only.
        raise NotImplementedError

    def update(self, borrower_id: int, data: BorrowerUpdate) -> BorrowerWithPerson:
        # TODO 8 · current, person = self.get(borrower_id)            (404 for free)
        # TODO 9 · changes = data.model_dump(exclude_unset=True, exclude={"person"}). Then, with
        #   the FINAL values (changes over current):
        #   - institutional_id changed and taken by ANOTHER borrower -> ConflictError
        #   - program_id changed and not None -> must exist (catalog service)
        #   - final type is STAFF and final program_id is not None -> BusinessRuleError
        #   Save replace(current, **changes) with the repository's update.
        # TODO 10 · If data.person is not None, person = person_service.update(person.id, ...).
        #   Return (borrower, person).
        raise NotImplementedError
