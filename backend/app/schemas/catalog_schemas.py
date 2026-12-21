"""Contracts of the catalogs (diagram CL-9): Create, Update and Response per catalog.

Each catalog keeps its own fields, plus a computed `label` shared by all four so the frontend
selectors can show any catalog the same way. The routes turn a model into its response with
RESPONSE_BY_TYPE[catalog_type].model_validate(entity).

Create and Update inherit from InputSchema (unknown fields -> 422, spaces stripped). Update is
partial: an omitted field keeps its value; null is only accepted where the field is optional.
Deactivating is an update with {"active": false}: catalogs are never deleted (RN-20).
"""

from typing import Self

from pydantic import BaseModel, ConfigDict, Field, computed_field, field_validator

from app.core.pagination import Page, PageSlice
from app.enums.catalogs import CatalogType
from app.models.catalog import Catalog
from app.schemas.common import InputSchema, reject_null

# Provisional limits, the same that F4 uses for the columns.
NAME_MAX = 90
CODE_MAX = 20
PLACE_MAX = 60
DESCRIPTION_MAX = 200


def _join(*parts: str | None) -> str:
    return " · ".join(part for part in parts if part)


class _CatalogSchema(BaseModel):
    """Common configuration: built from the domain dataclasses (from_attributes)."""

    model_config = ConfigDict(from_attributes=True)


# ----------------------------------------------------------------------------- item types
class ItemTypeBase(_CatalogSchema):
    name: str


class ItemTypeCreate(InputSchema):
    name: str = Field(min_length=1, max_length=NAME_MAX, examples=["Tableta"])


class ItemTypeUpdate(InputSchema):
    name: str | None = Field(default=None, min_length=1, max_length=NAME_MAX)
    active: bool | None = None

    @field_validator("name", "active")
    @classmethod
    def _required_not_null(cls, value: object) -> object:
        return reject_null(value)


class ItemTypeInDB(ItemTypeBase):
    id: int
    active: bool


class ItemTypeResponse(ItemTypeInDB):
    @computed_field  # type: ignore[prop-decorator]
    @property
    def label(self) -> str:
        return self.name


# ----------------------------------------------------------------------------- shelves
class ShelfBase(_CatalogSchema):
    code: str
    description: str | None = None


class ShelfCreate(InputSchema):
    code: str = Field(min_length=1, max_length=CODE_MAX, examples=["C-01"])
    description: str | None = Field(
        default=None, max_length=DESCRIPTION_MAX, examples=["Pasillo C, nivel 1"]
    )


class ShelfUpdate(InputSchema):
    code: str | None = Field(default=None, min_length=1, max_length=CODE_MAX)
    description: str | None = Field(default=None, max_length=DESCRIPTION_MAX)  # null erases
    active: bool | None = None

    @field_validator("code", "active")
    @classmethod
    def _required_not_null(cls, value: object) -> object:
        return reject_null(value)


class ShelfInDB(ShelfBase):
    id: int
    active: bool


class ShelfResponse(ShelfInDB):
    @computed_field  # type: ignore[prop-decorator]
    @property
    def label(self) -> str:
        return _join(self.code, self.description)


# ----------------------------------------------------------------------------- usage locations
class UsageLocationBase(_CatalogSchema):
    building: str
    area_type: str
    description: str | None = None


class UsageLocationCreate(InputSchema):
    building: str = Field(min_length=1, max_length=PLACE_MAX, examples=["Edificio C"])
    area_type: str = Field(min_length=1, max_length=PLACE_MAX, examples=["Aula"])
    description: str | None = Field(default=None, max_length=DESCRIPTION_MAX, examples=["C-104"])


class UsageLocationUpdate(InputSchema):
    building: str | None = Field(default=None, min_length=1, max_length=PLACE_MAX)
    area_type: str | None = Field(default=None, min_length=1, max_length=PLACE_MAX)
    description: str | None = Field(default=None, max_length=DESCRIPTION_MAX)  # null erases
    active: bool | None = None

    @field_validator("building", "area_type", "active")
    @classmethod
    def _required_not_null(cls, value: object) -> object:
        return reject_null(value)


class UsageLocationInDB(UsageLocationBase):
    id: int
    active: bool


class UsageLocationResponse(UsageLocationInDB):
    @computed_field  # type: ignore[prop-decorator]
    @property
    def label(self) -> str:
        return _join(self.building, self.area_type)


# ----------------------------------------------------------------------------- programs
class AcademicProgramBase(_CatalogSchema):
    code: str
    name: str


class AcademicProgramCreate(InputSchema):
    code: str = Field(min_length=1, max_length=CODE_MAX, examples=["ISC"])
    name: str = Field(
        min_length=1, max_length=NAME_MAX, examples=["Ingeniería en Sistemas Computacionales"]
    )


class AcademicProgramUpdate(InputSchema):
    code: str | None = Field(default=None, min_length=1, max_length=CODE_MAX)
    name: str | None = Field(default=None, min_length=1, max_length=NAME_MAX)
    active: bool | None = None

    @field_validator("code", "name", "active")
    @classmethod
    def _required_not_null(cls, value: object) -> object:
        return reject_null(value)


class AcademicProgramInDB(AcademicProgramBase):
    id: int
    active: bool


class AcademicProgramResponse(AcademicProgramInDB):
    @computed_field  # type: ignore[prop-decorator]
    @property
    def label(self) -> str:
        return _join(self.code, self.name)


# ----------------------------------------------------------------------------- shared
type CatalogResponse = (
    ItemTypeResponse | ShelfResponse | UsageLocationResponse | AcademicProgramResponse
)
type CatalogCreate = ItemTypeCreate | ShelfCreate | UsageLocationCreate | AcademicProgramCreate
type CatalogUpdate = ItemTypeUpdate | ShelfUpdate | UsageLocationUpdate | AcademicProgramUpdate

RESPONSE_BY_TYPE: dict[CatalogType, type[CatalogResponse]] = {
    CatalogType.ITEM_TYPES: ItemTypeResponse,
    CatalogType.SHELVES: ShelfResponse,
    CatalogType.LOCATIONS: UsageLocationResponse,
    CatalogType.PROGRAMS: AcademicProgramResponse,
}


class CatalogPage(Page[CatalogResponse]):
    """GET /catalogs/{catalog_type}: one page of a catalog."""

    @classmethod
    def from_domain(cls, catalog_type: CatalogType, page: PageSlice[Catalog]) -> Self:
        response_class = RESPONSE_BY_TYPE[catalog_type]
        return cls(
            items=[response_class.model_validate(entity) for entity in page.items],
            total=page.total,
            skip=page.skip,
            limit=page.limit,
        )
