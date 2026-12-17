"""Closed values of the catalogs module.

CatalogType lives here (not in schemas/catalog_schemas.py) because the repository also needs it
and the repository layer must not import schemas.
"""

from enum import StrEnum


class CatalogType(StrEnum):
    """The four catalogs. The values are the path segment: GET /api/v1/catalogs/{type}."""

    ITEM_TYPES = "item-types"
    SHELVES = "shelves"
    LOCATIONS = "locations"
    PROGRAMS = "programs"
