"""Closed values of loans and loan events (PT §5, §9.1)."""

from enum import StrEnum


class LoanStatus(StrEnum):
    """Derived from the loan items, never sent by the client. "Overdue" is NOT a status (ST-1)."""

    ACTIVE = "active"  # nothing returned yet
    PARTIAL = "partial"  # some items returned, some pending (RN-08)
    CLOSED = "closed"  # everything returned (RN-09)


class LoanEventType(StrEnum):
    CHECKOUT = "checkout"
    RETURN = "return"
