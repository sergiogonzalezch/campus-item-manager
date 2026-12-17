"""Reference data of the four catalogs (PT §5, prototype v0.7). See ADR-0001.

Seeding is a storage concern, so it lives in infrastructure and not in the catalogs module.
api/dependencies.py hands CATALOG_SEED to the memory repository; in F4 scripts/seed_catalogs.py
reuses the same tuples for MySQL (DRY).

The entities have no id: the repository assigns it when seeding (1, 2, 3… in this order).
The values are user-facing data, so they are in Spanish.
"""

from app.modules.catalogs.enums import CatalogType
from app.modules.catalogs.models import (
    AcademicProgram,
    Catalog,
    ItemType,
    Shelf,
    UsageLocation,
)

ITEM_TYPES: tuple[ItemType, ...] = (
    ItemType(name="Laptop"),
    ItemType(name="Proyector"),
    ItemType(name="Accesorio"),
    ItemType(name="Monitor"),
)

SHELVES: tuple[Shelf, ...] = (
    Shelf(code="A-01", description="Laptops"),
    Shelf(code="A-02", description="Proyectores"),
    Shelf(code="B-01", description="Accesorios y cables"),
    Shelf(code="B-02", description="Monitores"),
)

USAGE_LOCATIONS: tuple[UsageLocation, ...] = (
    UsageLocation(building="Edificio A", area_type="Aula"),
    UsageLocation(building="Edificio B", area_type="Laboratorio de cómputo"),
    UsageLocation(building="Biblioteca", area_type="Sala de estudio"),
    UsageLocation(building="Auditorio", area_type="Auditorio", description="Eventos"),
)

ACADEMIC_PROGRAMS: tuple[AcademicProgram, ...] = (
    AcademicProgram(code="ISC", name="Ingeniería en Sistemas Computacionales"),
    AcademicProgram(code="IIA", name="Ingeniería en Inteligencia Artificial"),
    AcademicProgram(code="LAE", name="Licenciatura en Administración de Empresas"),
    AcademicProgram(code="LCD", name="Licenciatura en Ciencia de Datos"),
)

CATALOG_SEED: dict[CatalogType, tuple[Catalog, ...]] = {
    CatalogType.ITEM_TYPES: ITEM_TYPES,
    CatalogType.SHELVES: SHELVES,
    CatalogType.LOCATIONS: USAGE_LOCATIONS,
    CatalogType.PROGRAMS: ACADEMIC_PROGRAMS,
}
