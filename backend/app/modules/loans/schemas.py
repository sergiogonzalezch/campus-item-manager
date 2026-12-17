"""Checkout and return contracts (PT §14.1, §14.2; diagram CL-8). F2 adds LoanPage.

There is no LoanUpdate: a loan is not edited, it is checked out and returned. The server
decides loan_number, dates, status and operator; none of them is accepted as input.
"""

from datetime import datetime
from typing import Self

from pydantic import AwareDatetime, BaseModel, ConfigDict, Field, computed_field, model_validator

from app.core.clock import utc_now
from app.modules.items.enums import ItemCondition
from app.modules.loans.enums import LoanStatus
from app.modules.loans.models import Loan

NOTES_MAX = 500
MAX_ITEMS_PER_LOAN = 50  # decided 2026-12-15: guards against oversized requests


class _InputSchema(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)


def _ensure_unique(ids: list[int], what: str) -> None:
    repeated = sorted({i for i in ids if ids.count(i) > 1})
    if repeated:
        raise ValueError(f"{what} repetidos: {repeated}")


# ----------------------------------------------------------------------------- checkout
class LoanItemCreate(_InputSchema):
    item_id: int = Field(gt=0)
    checkout_condition: ItemCondition

    @model_validator(mode="after")
    def _not_damaged(self) -> Self:
        # An ordinary checkout never hands out a damaged item (RN-05, RN-28).
        if self.checkout_condition is ItemCondition.DAMAGED:
            raise ValueError("No se entrega un artículo en condición dañada")
        return self


class LoanBase(_InputSchema):
    borrower_id: int = Field(gt=0)
    location_id: int = Field(gt=0)
    # AwareDatetime: a date without time zone is rejected (422); everything is UTC (PT §7.1).
    due_at: AwareDatetime | None = None


class LoanCreate(LoanBase):
    items: list[LoanItemCreate] = Field(min_length=1, max_length=MAX_ITEMS_PER_LOAN)

    @model_validator(mode="after")
    def _no_repeated_items(self) -> Self:
        _ensure_unique([item.item_id for item in self.items], "Artículos")  # RN-03
        return self


# ----------------------------------------------------------------------------- return
class ReturnItemCreate(_InputSchema):
    loan_item_id: int = Field(gt=0)
    return_condition: ItemCondition
    return_notes: str | None = Field(default=None, max_length=NOTES_MAX)


class ReturnCreate(_InputSchema):
    items: list[ReturnItemCreate] = Field(min_length=1, max_length=MAX_ITEMS_PER_LOAN)

    @model_validator(mode="after")
    def _no_repeated_loan_items(self) -> Self:
        _ensure_unique([item.loan_item_id for item in self.items], "Detalles")
        return self


# ----------------------------------------------------------------------------- output
class LoanItemResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    item_id: int
    checked_out_at: datetime
    checkout_condition: ItemCondition
    returned_at: datetime | None
    return_condition: ItemCondition | None
    return_notes: str | None

    @computed_field  # type: ignore[prop-decorator]
    @property
    def pending(self) -> bool:
        return self.returned_at is None


class LoanInDB(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    loan_number: str
    borrower_id: int
    location_id: int
    due_at: datetime | None
    status: LoanStatus
    loaned_at: datetime
    closed_at: datetime | None


class LoanResponse(LoanInDB):
    items: list[LoanItemResponse]
    pending_count: int
    is_overdue: bool = Field(description="Vencido: pasó due_at con artículos pendientes.")

    @classmethod
    def from_domain(cls, loan: Loan) -> Self:
        # The derived values come from the domain methods, so the rule lives in ONE place.
        return cls.model_validate(
            {
                **LoanInDB.model_validate(loan).model_dump(),
                "items": [LoanItemResponse.model_validate(item) for item in loan.items],
                "pending_count": loan.pending_count(),
                "is_overdue": loan.is_overdue(utc_now()),
            }
        )
