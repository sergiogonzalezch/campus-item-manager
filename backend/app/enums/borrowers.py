"""Closed values of the borrowers module (PT §5)."""

from enum import StrEnum


class BorrowerType(StrEnum):
    """Who the borrower is in the institution."""

    STUDENT = "student"
    FACULTY = "faculty"
    STAFF = "staff"
