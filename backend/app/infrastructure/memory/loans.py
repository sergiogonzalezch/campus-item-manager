"""In-memory LoanRepository. Stores and returns deep copies: a loan contains a list."""

from collections.abc import Iterable
from copy import deepcopy
from dataclasses import replace
from datetime import datetime

from app.core.pagination import PageSlice, paginate
from app.filters.loan_filters import LoanQuery
from app.models.loan import Loan, LoanEvent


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

    def list(self, query: LoanQuery, *, now: datetime) -> PageSlice[Loan]:
        def matches(loan: Loan) -> bool:
            if query.status is not None and loan.status is not query.status:
                return False
            if query.borrower_id is not None and loan.borrower_id != query.borrower_id:
                return False
            if query.location_id is not None and loan.location_id != query.location_id:
                return False
            # The period includes its start and excludes its end (PT §12).
            if query.date_from is not None and loan.loaned_at < query.date_from:
                return False
            if query.date_to is not None and loan.loaned_at >= query.date_to:
                return False
            if query.only_pending and not loan.has_pending():
                return False
            return not query.only_overdue or loan.is_overdue(now)

        newest_first = reversed(self._loans.values())
        return paginate((deepcopy(loan) for loan in newest_first if matches(loan)), query)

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

    def pending_item_ids(self) -> set[int]:
        return {
            loan_item.item_id
            for loan in self._loans.values()
            for loan_item in loan.items
            if loan_item.is_pending()
        }

    def items_with_pending_checkout(self, item_ids: Iterable[int]) -> set[int]:
        wanted = set(item_ids)
        return {
            loan_item.item_id
            for loan in self._loans.values()
            for loan_item in loan.items
            if loan_item.is_pending() and loan_item.item_id in wanted
        }
