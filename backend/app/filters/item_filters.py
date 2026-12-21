"""Search parameters of the inventory (PT §9.4, equipment selector). D-17: Pydantic, no FastAPI.

The route receives ItemQuery (filters + pagination) through ItemQueryDep in api/dependencies.py
and hands it to the service unchanged; the repository applies it.
"""

from pydantic import Field

from app.core.pagination import PaginationParams
from app.enums.items import ItemCondition, OperationalStatus
from app.filters.common import FilterSchema, SearchText


class ItemFilters(FilterSchema):
    text: SearchText = Field(None, description="Busca en nombre, etiqueta o código de barras.")
    item_type_id: int | None = None
    shelf_id: int | None = None
    operational_status: OperationalStatus | None = None
    condition: ItemCondition | None = None
    only_available: bool = False


class ItemQuery(ItemFilters, PaginationParams):
    """Query string of GET /items: filters and pagination in ONE model (D-17)."""
