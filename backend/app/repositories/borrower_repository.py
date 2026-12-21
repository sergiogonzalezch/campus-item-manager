"""Borrower repository contract."""

from typing import Protocol

from app.core.pagination import PageSlice
from app.filters.borrower_filters import BorrowerQuery
from app.models.borrower import Borrower


class BorrowerRepository(Protocol):
    def get(self, borrower_id: int) -> Borrower | None: ...

    def find_by_institutional_id(self, institutional_id: str) -> Borrower | None:
        """Exact match. Used by the service to reject duplicates (409)."""
        ...

    def list(self, query: BorrowerQuery, *, person_ids: set[int]) -> PageSlice[Borrower]:
        """One page of borrowers in id order, with the total that matched the filters.

        `text` matches the institutional ID, or the person when its id is in `person_ids` (the
        service resolves the name search, because the name belongs to the person).
        """
        ...

    def add(self, borrower: Borrower) -> Borrower:
        """Store a new borrower and return it with its assigned id."""
        ...

    def update(self, borrower: Borrower) -> Borrower | None:
        """Replace an existing borrower (matched by id). None if it does not exist."""
        ...
