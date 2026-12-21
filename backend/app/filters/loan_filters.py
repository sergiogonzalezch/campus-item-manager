"""Search parameters of loans (PT §12 intervals, §14). D-17: Pydantic, no FastAPI.

The period filters loaned_at with the start INCLUDED and the end EXCLUDED, in UTC: a day is
[2026-03-01T00:00Z, 2026-03-02T00:00Z). Both ends must carry a time zone.
"""

from typing import Self

from pydantic import AwareDatetime, Field, model_validator

from app.core.pagination import PaginationParams
from app.enums.loans import LoanStatus
from app.filters.common import FilterSchema


class LoanFilters(FilterSchema):
    status: LoanStatus | None = None
    borrower_id: int | None = None
    location_id: int | None = None
    date_from: AwareDatetime | None = Field(None, description="Inicio del periodo (incluido).")
    date_to: AwareDatetime | None = Field(None, description="Fin del periodo (excluido).")
    only_pending: bool = Field(False, description="Solo préstamos con artículos sin devolver.")
    only_overdue: bool = Field(False, description="Solo préstamos vencidos con pendientes.")

    @model_validator(mode="after")
    def _period_in_order(self) -> Self:
        if self.date_from and self.date_to and self.date_from >= self.date_to:
            # Spanish: the client sees it inside the 422.
            raise ValueError("date_from debe ser anterior a date_to")
        return self


class LoanQuery(LoanFilters, PaginationParams):
    """Query string of GET /loans: filters and pagination in ONE model (D-17)."""
