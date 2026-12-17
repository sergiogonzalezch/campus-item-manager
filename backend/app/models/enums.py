"""Closed values of the domain (PT §5), grouped by entity.

They live in the models layer because models, schemas, repositories and services all use them,
and models import nothing above them. Values are the API's English wire values.
"""

from enum import StrEnum

# ---- catalogs -----------------------------------------------------------------------------------


class CatalogType(StrEnum):
    """The four catalogs. The values are the path segment: GET /api/v1/catalogs/{type}."""

    ITEM_TYPES = "item-types"
    SHELVES = "shelves"
    LOCATIONS = "locations"
    PROGRAMS = "programs"


# ---- borrowers ----------------------------------------------------------------------------------


class BorrowerType(StrEnum):
    """Who the borrower is in the institution."""

    STUDENT = "student"
    FACULTY = "faculty"
    STAFF = "staff"


# ---- items (ItemCondition is also used by loans) ------------------------------------------------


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


# ---- loans --------------------------------------------------------------------------------------


class LoanStatus(StrEnum):
    """Derived from the loan items, never sent by the client. "Overdue" is NOT a status (ST-1)."""

    ACTIVE = "active"  # nothing returned yet
    PARTIAL = "partial"  # some items returned, some pending (RN-08)
    CLOSED = "closed"  # everything returned (RN-09)


class LoanEventType(StrEnum):
    CHECKOUT = "checkout"
    RETURN = "return"
