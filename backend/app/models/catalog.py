"""Catalog entities (PT §5, §7). Catalogs are deactivated, never deleted (RN-20)."""

from dataclasses import dataclass

from app.enums.catalogs import CatalogType


def _key_part(value: str | None) -> str:
    """Uniqueness ignores case and surrounding spaces: "a-01 " and "A-01" are the same."""
    return (value or "").strip().casefold()


@dataclass(kw_only=True)
class ItemType:
    id: int = 0
    name: str
    active: bool = True

    def unique_key(self) -> tuple[str, ...]:
        return (_key_part(self.name),)


@dataclass(kw_only=True)
class Shelf:
    id: int = 0
    code: str
    description: str | None = None
    active: bool = True

    def unique_key(self) -> tuple[str, ...]:
        return (_key_part(self.code),)


@dataclass(kw_only=True)
class UsageLocation:
    id: int = 0
    building: str
    area_type: str
    description: str | None = None
    active: bool = True

    def unique_key(self) -> tuple[str, ...]:
        # A building has several classrooms: the description tells them apart.
        return (_key_part(self.building), _key_part(self.area_type), _key_part(self.description))


@dataclass(kw_only=True)
class AcademicProgram:
    id: int = 0
    code: str
    name: str
    active: bool = True

    def unique_key(self) -> tuple[str, ...]:
        return (_key_part(self.code),)


type Catalog = ItemType | Shelf | UsageLocation | AcademicProgram

# Which entity class each catalog holds. The service builds new entries with it and the
# repositories use it to refuse a Shelf stored as an ItemType.
ENTITY_CLASS: dict[CatalogType, type[Catalog]] = {
    CatalogType.ITEM_TYPES: ItemType,
    CatalogType.SHELVES: Shelf,
    CatalogType.LOCATIONS: UsageLocation,
    CatalogType.PROGRAMS: AcademicProgram,
}
