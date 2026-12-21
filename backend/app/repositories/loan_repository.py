"""Loan repository contract (PT §8). It also answers items' PendingCheckoutReader."""

from collections.abc import Iterable
from datetime import datetime
from typing import Protocol

from app.core.pagination import PageSlice
from app.filters.loan_filters import LoanQuery
from app.models.loan import Loan, LoanEvent


class LoanRepository(Protocol):
    def get_with_items(self, loan_id: int) -> Loan | None:
        """The loan with its loan items (in F4 this loads them in the same query)."""
        ...

    def list(self, query: LoanQuery, *, now: datetime) -> PageSlice[Loan]:
        """One page of loans, newest first, with the total that matched the filters.

        `now` decides `only_overdue` (overdue is derived, not stored: ST-1).
        """
        ...

    def save(self, loan: Loan) -> Loan:
        """Insert (id 0) or replace the whole loan at once; assigns missing ids."""
        ...

    def next_loan_number(self, year: int) -> str:
        """Consecutive per year: PR-2026-00001."""
        ...

    def record_event(self, event: LoanEvent) -> LoanEvent: ...

    def items_with_pending_checkout(self, item_ids: Iterable[int]) -> set[int]:
        """The subset of item_ids with a loan item not yet returned (RN-04)."""
        ...
