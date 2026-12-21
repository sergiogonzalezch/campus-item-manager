"""In-memory PersonRepository. Stores and returns copies (see memory/catalogs.py)."""

from dataclasses import replace

from app.infrastructure.memory.text import contains
from app.models.person import Person


class PersonMemoryRepository:
    def __init__(self) -> None:
        self._data: dict[int, Person] = {}
        self._next_id = 1

    def get(self, person_id: int) -> Person | None:
        person = self._data.get(person_id)
        return replace(person) if person is not None else None

    def find_by_email(self, email: str) -> Person | None:
        wanted = email.casefold()
        for person in self._data.values():
            if person.institutional_email and person.institutional_email.casefold() == wanted:
                return replace(person)
        return None

    def ids_matching_name(self, text: str) -> set[int]:
        return {person.id for person in self._data.values() if contains(person.full_name, text)}

    def add(self, person: Person) -> Person:
        stored = replace(person, id=self._next_id)
        self._next_id += 1
        self._data[stored.id] = stored
        return replace(stored)

    def update(self, person: Person) -> Person | None:
        if person.id not in self._data:
            return None
        self._data[person.id] = replace(person)
        return replace(person)
