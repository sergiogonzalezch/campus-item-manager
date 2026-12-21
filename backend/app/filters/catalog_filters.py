"""Search parameters of a catalog list. D-17: Pydantic, no FastAPI."""

from pydantic import Field

from app.core.pagination import PaginationParams
from app.filters.common import FilterSchema


class CatalogFilters(FilterSchema):
    # Forms only offer active entries; the catalog screens ask for all of them.
    only_active: bool = Field(True, description="Solo las entradas activas.")


class CatalogQuery(CatalogFilters, PaginationParams):
    """Query string of GET /catalogs/{type}: filters and pagination in ONE model (D-17)."""
