"""In-memory implementation of CatalogRepository. Kept after F4 for unit tests.

It starts empty unless it RECEIVES initial data: api/dependencies.py passes CATALOG_SEED, and a
test can pass its own entries (or none). The repository does not know where the data comes from.

It stores and returns copies, so a caller that mutates an entity does not change the stored
data until it calls update() (the same behavior a database gives).
"""

from collections.abc import Iterable, Mapping
from dataclasses import replace

from app.core.pagination import PageSlice, paginate
from app.enums.catalogs import CatalogType
from app.filters.catalog_filters import CatalogQuery
from app.models.catalog import ENTITY_CLASS, Catalog


class CatalogMemoryRepository:
    def __init__(self, seed: Mapping[CatalogType, Iterable[Catalog]] | None = None) -> None:
        self._data: dict[CatalogType, dict[int, Catalog]] = {t: {} for t in CatalogType}
        self._next_id: dict[CatalogType, int] = dict.fromkeys(CatalogType, 1)
        for catalog_type, entities in (seed or {}).items():
            for entity in entities:
                self.add(catalog_type, entity)

    def list(self, catalog_type: CatalogType, query: CatalogQuery) -> PageSlice[Catalog]:
        matched = (
            replace(entity)
            for entity in self._data[catalog_type].values()
            if entity.active or not query.only_active
        )
        return paginate(matched, query)

    def get(self, catalog_type: CatalogType, catalog_id: int) -> Catalog | None:
        entity = self._data[catalog_type].get(catalog_id)
        return replace(entity) if entity is not None else None

    def find_by_unique_key(self, catalog_type: CatalogType, key: tuple[str, ...]) -> Catalog | None:
        for entity in self._data[catalog_type].values():
            if entity.unique_key() == key:
                return replace(entity)
        return None

    def add(self, catalog_type: CatalogType, entity: Catalog) -> Catalog:
        self._check_class(catalog_type, entity)
        new_id = self._next_id[catalog_type]
        self._next_id[catalog_type] += 1
        stored = replace(entity, id=new_id)
        self._data[catalog_type][new_id] = stored
        return replace(stored)

    def update(self, catalog_type: CatalogType, entity: Catalog) -> Catalog | None:
        self._check_class(catalog_type, entity)
        if entity.id not in self._data[catalog_type]:
            return None
        self._data[catalog_type][entity.id] = replace(entity)
        return replace(entity)

    @staticmethod
    def _check_class(catalog_type: CatalogType, entity: Catalog) -> None:
        expected = ENTITY_CLASS[catalog_type]
        if not isinstance(entity, expected):
            # Programming error, not a business rule: it never reaches the client as a 4xx.
            raise TypeError(f"{catalog_type.value} expects {expected.__name__}")
