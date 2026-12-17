"""Catalog repository contract: WHAT the service needs from the data, not how it is stored.

The service depends on this Protocol only. CatalogMemoryRepository (F1) and
CatalogSqlRepository (F4) implement it. A repository never decides: it returns None or a
list, and the service chooses the domain error.
"""

from collections.abc import Sequence
from typing import Protocol

from app.modules.catalogs.enums import CatalogType
from app.modules.catalogs.models import Catalog


class CatalogRepository(Protocol):
    def list(self, catalog_type: CatalogType, only_active: bool) -> Sequence[Catalog]:
        """Every entry of one catalog, in id order; only the active ones if asked."""
        ...

    def get(self, catalog_type: CatalogType, catalog_id: int) -> Catalog | None:
        """One entry, or None if it does not exist in that catalog."""
        ...

    def add(self, catalog_type: CatalogType, entity: Catalog) -> Catalog:
        """Store a new entry and return it with its assigned id."""
        ...

    def update(self, catalog_type: CatalogType, entity: Catalog) -> Catalog | None:
        """Replace an existing entry (matched by id). None if it does not exist."""
        ...
