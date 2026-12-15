"""Person repository contract. It returns None when something does not exist; it never decides."""

from typing import Protocol

from app.modules.people.models import Person


class PersonRepository(Protocol):
    def get(self, person_id: int) -> Person | None: ...

    def find_by_email(self, email: str) -> Person | None:
        """Case-insensitive match. Used by the service to reject duplicates (F2)."""
        ...

    def add(self, person: Person) -> Person:
        """Store a new person and return it with its assigned id."""
        ...

    def update(self, person: Person) -> Person | None:
        """Replace an existing person (matched by id). None if it does not exist."""
        ...
