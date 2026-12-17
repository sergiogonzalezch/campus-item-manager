"""Output contracts of the catalogs (diagram CL-9). F2 adds the Create and Update schemas.

Each catalog keeps its own fields, plus a computed `label` shared by all four so the frontend
selectors can show any catalog the same way. The router turns a model into its response
with RESPONSE_BY_TYPE[catalog_type].model_validate(entity).
"""

from pydantic import BaseModel, ConfigDict, computed_field

from app.modules.catalogs.enums import CatalogType


def _join(*parts: str | None) -> str:
    return " · ".join(part for part in parts if part)


class _CatalogSchema(BaseModel):
    """Common configuration: built from the domain dataclasses (from_attributes)."""

    model_config = ConfigDict(from_attributes=True)


# ----------------------------------------------------------------------------- item types
class ItemTypeBase(_CatalogSchema):
    name: str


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

RESPONSE_BY_TYPE: dict[CatalogType, type[CatalogResponse]] = {
    CatalogType.ITEM_TYPES: ItemTypeResponse,
    CatalogType.SHELVES: ShelfResponse,
    CatalogType.LOCATIONS: UsageLocationResponse,
    CatalogType.PROGRAMS: AcademicProgramResponse,
}
