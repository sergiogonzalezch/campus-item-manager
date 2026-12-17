"""Borrower repository contract. F2 adds filters and pagination to list()."""

from collections.abc import Sequence
from typing import Protocol

from app.modules.borrowers.models import Borrower


class BorrowerRepository(Protocol):
    def get(self, borrower_id: int) -> Borrower | None: ...

    def find_by_institutional_id(self, institutional_id: str) -> Borrower | None:
        """Exact match. Used by the service to reject duplicates (409)."""
        ...

    def list(self) -> Sequence[Borrower]:
        """Every borrower, active or not, in id order. F2: list(filters, pagination)."""
        ...

    def add(self, borrower: Borrower) -> Borrower:
        """Store a new borrower and return it with its assigned id."""
        ...

    def update(self, borrower: Borrower) -> Borrower | None:
        """Replace an existing borrower (matched by id). None if it does not exist."""
        ...
