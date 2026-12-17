"""The loan and its parts (PT §6, §7, §8). The domain's own behavior lives here.

These methods only look at the loan itself. Anything that needs other data (does the item
exist, is it lendable) is the service's job.
"""

from dataclasses import dataclass, field
from datetime import datetime

from app.core.exceptions import BusinessRuleError, ConflictError
from app.modules.items.enums import ItemCondition
from app.modules.loans.enums import LoanEventType, LoanStatus


@dataclass(kw_only=True)
class LoanItem:
    """One item inside a loan: its checkout and, later, its return."""

    id: int = 0
    item_id: int
    checked_out_at: datetime
    checkout_condition: ItemCondition  # fixed at checkout, never modified (RN-30)
    returned_at: datetime | None = None
    return_condition: ItemCondition | None = None
    return_notes: str | None = None
    return_event_id: int | None = None

    def is_pending(self) -> bool:
        return self.returned_at is None

    def register_return(
        self,
        condition: ItemCondition,
        notes: str | None,
        returned_at: datetime,
        event_id: int,
    ) -> None:
        if not self.is_pending():
            raise ConflictError(  # RN-07
                f"El detalle {self.id} ya fue devuelto",
                details={"loan_item_id": self.id},
            )
        if returned_at < self.checked_out_at:
            raise BusinessRuleError(  # RN-16
                "La devolución no puede ser anterior a la entrega",
                details={"loan_item_id": self.id},
            )
        self.returned_at = returned_at
        self.return_condition = condition
        self.return_notes = notes
        self.return_event_id = event_id
        # checkout_condition is deliberately untouched (RN-30).


@dataclass(kw_only=True)
class Loan:
    id: int = 0
    loan_number: str
    borrower_id: int
    location_id: int
    status: LoanStatus = LoanStatus.ACTIVE
    loaned_at: datetime
    due_at: datetime | None = None
    closed_at: datetime | None = None
    items: list[LoanItem] = field(default_factory=list)

    def has_pending(self) -> bool:
        return any(item.is_pending() for item in self.items)

    def pending_count(self) -> int:
        return sum(1 for item in self.items if item.is_pending())

    def is_overdue(self, now: datetime) -> bool:
        """Derived, not a status: past due_at with something still out."""
        return self.due_at is not None and self.has_pending() and now > self.due_at

    def recalculate_status(self, now: datetime) -> None:
        """RN-08 / RN-09: the status follows the loan items; the client never sets it."""
        if not self.has_pending():
            self.status = LoanStatus.CLOSED
            self.closed_at = now
        elif any(not item.is_pending() for item in self.items):
            self.status = LoanStatus.PARTIAL
        else:
            self.status = LoanStatus.ACTIVE


@dataclass(kw_only=True)
class LoanEvent:
    """A service performed by an operator: a checkout or a return (PT §9.1)."""

    id: int = 0
    loan_id: int
    user_id: int
    type: LoanEventType
    occurred_at: datetime
