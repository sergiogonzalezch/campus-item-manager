"""Closed values of the inventory (PT §5). ItemCondition is also used by loans."""

from enum import StrEnum


class OperationalStatus(StrEnum):
    """Operational status of an inventory item."""

    ACTIVE = "active"
    UNDER_REVIEW = "under_review"
    RETIRED = "retired"


class ItemCondition(StrEnum):
    """Physical condition of an inventory item."""

    GOOD = "good"
    FAIR = "fair"
    DAMAGED = "damaged"
