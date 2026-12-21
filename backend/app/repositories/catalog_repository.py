"""Catalog repository contract: WHAT the service needs from the data, not how it is stored.

The service depends on this Protocol only. CatalogMemoryRepository (F1) and
CatalogSqlRepository (F4) implement it. A repository never decides: it returns None or a
list, and the service chooses the domain error.
"""

from typing import Protocol

from app.core.pagination import PageSlice
from app.enums.catalogs import CatalogType
from app.filters.catalog_filters import CatalogQuery
from app.models.catalog import Catalog


class CatalogRepository(Protocol):
    def list(self, catalog_type: CatalogType, query: CatalogQuery) -> PageSlice[Catalog]:
        """One page of a catalog, in id order, with the total that matched the filters."""
        ...

    def get(self, catalog_type: CatalogType, catalog_id: int) -> Catalog | None:
        """One entry, or None if it does not exist in that catalog."""
        ...

    def find_by_unique_key(self, catalog_type: CatalogType, key: tuple[str, ...]) -> Catalog | None:
        """The entry whose unique_key() equals `key`. Used to reject duplicates (RN-26)."""
        ...

    def add(self, catalog_type: CatalogType, entity: Catalog) -> Catalog:
        """Store a new entry and return it with its assigned id."""
        ...

    def update(self, catalog_type: CatalogType, entity: Catalog) -> Catalog | None:
        """Replace an existing entry (matched by id). None if it does not exist."""
        ...
