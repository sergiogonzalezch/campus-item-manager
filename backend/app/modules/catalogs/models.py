"""Catalog entities (PT §5, §7). Catalogs are deactivated, never deleted (RN-20)."""

from dataclasses import dataclass


@dataclass(kw_only=True)
class ItemType:
    id: int = 0
    name: str
    active: bool = True


@dataclass(kw_only=True)
class Shelf:
    id: int = 0
    code: str
    description: str | None = None
    active: bool = True


@dataclass(kw_only=True)
class UsageLocation:
    id: int = 0
    building: str
    area_type: str
    description: str | None = None
    active: bool = True


@dataclass(kw_only=True)
class AcademicProgram:
    id: int = 0
    code: str
    name: str
    active: bool = True


type Catalog = ItemType | Shelf | UsageLocation | AcademicProgram
