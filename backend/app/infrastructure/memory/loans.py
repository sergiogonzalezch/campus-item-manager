"""In-memory LoanRepository. Stores and returns deep copies: a loan contains a list."""

from collections.abc import Iterable, Sequence
from copy import deepcopy
from dataclasses import replace

from app.modules.loans.models import Loan, LoanEvent


class LoanMemoryRepository:
    def __init__(self) -> None:
        self._loans: dict[int, Loan] = {}
        self._events: dict[int, LoanEvent] = {}
        self._next_loan_id = 1
        self._next_loan_item_id = 1
        self._next_event_id = 1
        self._numbers_per_year: dict[int, int] = {}

    def get_with_items(self, loan_id: int) -> Loan | None:
        loan = self._loans.get(loan_id)
        return deepcopy(loan) if loan is not None else None

    def list(self) -> Sequence[Loan]:
        return [deepcopy(loan) for loan in reversed(self._loans.values())]

    def save(self, loan: Loan) -> Loan:
        stored = deepcopy(loan)
        if stored.id == 0:
            stored.id = self._next_loan_id
            self._next_loan_id += 1
        for item in stored.items:
            if item.id == 0:
                item.id = self._next_loan_item_id
                self._next_loan_item_id += 1
        # One assignment replaces the whole loan: no half-saved state (RN-17).
        self._loans[stored.id] = stored
        return deepcopy(stored)

    def next_loan_number(self, year: int) -> str:
        sequence = self._numbers_per_year.get(year, 0) + 1
        self._numbers_per_year[year] = sequence
        return f"PR-{year}-{sequence:05d}"

    def record_event(self, event: LoanEvent) -> LoanEvent:
        stored = replace(event, id=self._next_event_id)
        self._next_event_id += 1
        self._events[stored.id] = stored
        return replace(stored)

    def items_with_pending_checkout(self, item_ids: Iterable[int]) -> set[int]:
        wanted = set(item_ids)
        return {
            loan_item.item_id
            for loan in self._loans.values()
            for loan_item in loan.items
            if loan_item.is_pending() and loan_item.item_id in wanted
        }
