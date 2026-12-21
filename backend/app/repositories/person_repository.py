"""Person repository contract. It returns None when something does not exist; it never decides."""

from typing import Protocol

from app.models.person import Person


class PersonRepository(Protocol):
    def get(self, person_id: int) -> Person | None: ...

    def find_by_email(self, email: str) -> Person | None:
        """Case-insensitive match. Used by the service to reject duplicates (409)."""
        ...

    def ids_matching_name(self, text: str) -> set[int]:
        """Ids of the people whose full name contains `text` (case- and accent-insensitive)."""
        ...

    def add(self, person: Person) -> Person:
        """Store a new person and return it with its assigned id."""
        ...

    def update(self, person: Person) -> Person | None:
        """Replace an existing person (matched by id). None if it does not exist."""
        ...
