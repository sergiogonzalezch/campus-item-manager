"""Item input and output contracts (diagram CL-7). Limits from PT §14.3. Page: ItemPage.

The response carries the computed `available`, which depends on loans; the service returns
the pair (Item, available) and the router builds ItemResponse.from_domain(item, available).
"""

from datetime import datetime
from typing import Self

from pydantic import BaseModel, ConfigDict, Field, field_validator

from app.core.pagination import Page, PageSlice
from app.enums.items import ItemCondition, OperationalStatus
from app.models.item import Item
from app.schemas.common import InputSchema, reject_null

NAME_MAX = 90
ASSET_TAG_MAX = 30
SERIAL_MAX = 50
BARCODE_MAX = 50
DESCRIPTION_MAX = 500


class ItemBase(InputSchema):
    name: str = Field(min_length=1, max_length=NAME_MAX, examples=["Laptop Dell Latitude"])
    asset_tag: str = Field(min_length=1, max_length=ASSET_TAG_MAX, examples=["INV-000123"])
    serial_number: str | None = Field(default=None, max_length=SERIAL_MAX)
    barcode: str = Field(min_length=1, max_length=BARCODE_MAX, examples=["7501234567890"])
    description: str = Field(default="", max_length=DESCRIPTION_MAX)
    item_type_id: int = Field(gt=0)
    shelf_id: int = Field(gt=0)


class ItemCreate(ItemBase):
    current_condition: ItemCondition


class ItemUpdate(InputSchema):
    """Partial update. No operational_status: retirement is its own flow (F6)."""

    name: str | None = Field(default=None, min_length=1, max_length=NAME_MAX)
    asset_tag: str | None = Field(default=None, min_length=1, max_length=ASSET_TAG_MAX)
    serial_number: str | None = Field(default=None, max_length=SERIAL_MAX)
    barcode: str | None = Field(default=None, min_length=1, max_length=BARCODE_MAX)
    description: str | None = Field(default=None, max_length=DESCRIPTION_MAX)
    item_type_id: int | None = Field(default=None, gt=0)
    shelf_id: int | None = Field(default=None, gt=0)
    current_condition: ItemCondition | None = None

    # Omitted keeps the value; null erases it. Only serial_number may be erased.
    @field_validator(
        "name",
        "asset_tag",
        "barcode",
        "description",
        "item_type_id",
        "shelf_id",
        "current_condition",
    )
    @classmethod
    def _required_not_null(cls, value: object) -> object:
        return reject_null(value)


class ItemInDB(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    asset_tag: str
    serial_number: str | None
    barcode: str
    description: str
    item_type_id: int
    shelf_id: int
    operational_status: OperationalStatus
    current_condition: ItemCondition
    image_key: str | None
    registered_at: datetime


class ItemResponse(ItemInDB):
    available: bool = Field(
        description="Se puede prestar ahora: activo, no dañado y sin entrega pendiente (PT §5.1)."
    )

    @classmethod
    def from_domain(cls, item: Item, available: bool) -> Self:
        return cls.model_validate(
            {**ItemInDB.model_validate(item).model_dump(), "available": available}
        )


class ItemPage(Page[ItemResponse]):
    """GET /items: one page of items with their availability."""

    @classmethod
    def from_domain(cls, page: PageSlice[tuple[Item, bool]]) -> Self:
        return cls(
            items=[ItemResponse.from_domain(item, available) for item, available in page.items],
            total=page.total,
            skip=page.skip,
            limit=page.limit,
        )
