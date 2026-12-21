"""Person rules, used by other services (borrowers in F1, users in F5). No endpoints of its own."""

from dataclasses import replace

from app.core.exceptions import DuplicateError, NotFoundError
from app.models.person import Person
from app.repositories.person_repository import PersonRepository
from app.schemas.person_schemas import PersonCreate, PersonUpdate


class PersonService:
    def __init__(self, repository: PersonRepository) -> None:
        self._repository = repository

    def create(self, data: PersonCreate) -> Person:
        # The schema field names match the dataclass, so the dump unpacks straight into it.
        # id is left at its default (0): the repository assigns the real one in add().
        self._ensure_email_free(data.institutional_email, own_id=None)
        return self._repository.add(Person(**data.model_dump()))

    def get(self, person_id: int) -> Person:
        person = self._repository.get(person_id)
        if person is None:
            raise NotFoundError("persona", person_id)
        return person

    def ids_matching_name(self, text: str) -> set[int]:
        """For the borrowers search: the person's name lives here, not in the borrower."""
        return self._repository.ids_matching_name(text)

    def update(self, person_id: int, data: PersonUpdate) -> Person:
        # 1. Reuse get(): the "does not exist -> 404" rule lives in ONE place.
        current = self.get(person_id)

        # 2. Only the keys the client SENT (exclude_unset). A None here is a real
        #    "erase this field" request, e.g. {"second_surname": null}; a field that was not
        #    sent does not appear at all, so it keeps its current value.
        changes = data.model_dump(exclude_unset=True)
        if "institutional_email" in changes:
            self._ensure_email_free(changes["institutional_email"], own_id=person_id)

        # 3. replace() builds a NEW Person with the changes applied; `current` is untouched.
        updated = self._repository.update(replace(current, **changes))

        # The repository answers Person | None. After get() it cannot be None (unless the
        # person vanished in between), but the type says it may: handle it the same way.
        if updated is None:
            raise NotFoundError("persona", person_id)
        return updated

    def _ensure_email_free(self, email: str | None, *, own_id: int | None) -> None:
        """An institutional email belongs to one person only (case-insensitive).

        Sending your OWN current email again in a PATCH is fine (own_id). No email is fine.
        """
        if email is None:
            return
        other = self._repository.find_by_email(email)
        if other is not None and other.id != own_id:
            raise DuplicateError(
                f"Ya existe una persona con el correo {email}",
                field="institutional_email",
                value=email,
            )
