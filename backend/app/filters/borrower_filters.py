"""Search parameters of the borrowers list. D-17: Pydantic, no FastAPI."""

from pydantic import Field

from app.core.pagination import PaginationParams
from app.enums.borrowers import BorrowerType
from app.filters.common import FilterSchema, SearchText


class BorrowerFilters(FilterSchema):
    text: SearchText = Field(None, description="Busca en el nombre completo o en la matrícula.")
    type: BorrowerType | None = None
    active: bool | None = None


class BorrowerQuery(BorrowerFilters, PaginationParams):
    """Query string of GET /borrowers: filters and pagination in ONE model (D-17)."""
