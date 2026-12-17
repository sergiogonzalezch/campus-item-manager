"""The borrower: the role of a person who receives items (PT §7, §7.1)."""

from dataclasses import dataclass

from app.modules.borrowers.enums import BorrowerType


@dataclass(kw_only=True)
class Borrower:
    """A person in the borrower role."""

    id: int = 0
    person_id: int
    program_id: int | None = None
    type: BorrowerType
    institutional_id: str
    active: bool = True
