"""In-memory BorrowerRepository. Stores and returns copies (see memory/catalogs.py)."""

from dataclasses import replace

from app.core.pagination import PageSlice, paginate
from app.filters.borrower_filters import BorrowerQuery
from app.infrastructure.memory.text import contains
from app.models.borrower import Borrower


class BorrowerMemoryRepository:
    def __init__(self) -> None:
        self._data: dict[int, Borrower] = {}
        self._next_id = 1

    def get(self, borrower_id: int) -> Borrower | None:
        borrower = self._data.get(borrower_id)
        return replace(borrower) if borrower is not None else None

    def find_by_institutional_id(self, institutional_id: str) -> Borrower | None:
        for borrower in self._data.values():
            if borrower.institutional_id == institutional_id:
                return replace(borrower)
        return None

    def list(self, query: BorrowerQuery, *, person_ids: set[int]) -> PageSlice[Borrower]:
        def matches(borrower: Borrower) -> bool:
            if query.type is not None and borrower.type is not query.type:
                return False
            if query.active is not None and borrower.active is not query.active:
                return False
            if query.text is not None:
                return contains(borrower.institutional_id, query.text) or (
                    borrower.person_id in person_ids
                )
            return True

        return paginate((replace(b) for b in self._data.values() if matches(b)), query)

    def add(self, borrower: Borrower) -> Borrower:
        stored = replace(borrower, id=self._next_id)
        self._next_id += 1
        self._data[stored.id] = stored
        return replace(stored)

    def update(self, borrower: Borrower) -> Borrower | None:
        if borrower.id not in self._data:
            return None
        self._data[borrower.id] = replace(borrower)
        return replace(borrower)
