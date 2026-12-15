"""In-memory BorrowerRepository. Stores and returns copies (see catalogs/repository_memory.py)."""

from collections.abc import Sequence
from dataclasses import replace

from app.modules.borrowers.models import Borrower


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

    def list(self) -> Sequence[Borrower]:
        return [replace(borrower) for borrower in self._data.values()]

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
