"""Person rules, used by other services (borrowers in F1, users in F5). No endpoints of its own."""

from dataclasses import replace

from app.core.exceptions import NotFoundError
from app.modules.people.models import Person
from app.modules.people.repository import PersonRepository
from app.modules.people.schemas import PersonCreate, PersonUpdate


class PersonService:
    def __init__(self, repository: PersonRepository) -> None:
        self._repository = repository

    def create(self, data: PersonCreate) -> Person:
        # The schema field names match the dataclass, so the dump unpacks straight into it.
        # id is left at its default (0): the repository assigns the real one in add().
        return self._repository.add(Person(**data.model_dump()))

    def get(self, person_id: int) -> Person:
        person = self._repository.get(person_id)
        if person is None:
            raise NotFoundError("persona", person_id)
        return person

    def update(self, person_id: int, data: PersonUpdate) -> Person:
        # 1. Reuse get(): the "does not exist -> 404" rule lives in ONE place.
        current = self.get(person_id)

        # 2. Only the keys the client SENT (exclude_unset). A None here is a real
        #    "erase this field" request, e.g. {"second_surname": null}; a field that was not
        #    sent does not appear at all, so it keeps its current value.
        changes = data.model_dump(exclude_unset=True)

        # 3. replace() builds a NEW Person with the changes applied; `current` is untouched.
        updated = self._repository.update(replace(current, **changes))

        # The repository answers Person | None. After get() it cannot be None (unless the
        # person vanished in between), but the type says it may: handle it the same way.
        if updated is None:
            raise NotFoundError("persona", person_id)
        return updated

    # F2 · create/update: reject an institutional_email already used by ANOTHER person
    #      (repository.find_by_email) with ConflictError.
