"""In-memory ItemRepository. Stores and returns copies (see memory/catalogs.py)."""

from collections.abc import Callable, Iterable
from dataclasses import replace

from app.core.pagination import PageSlice, paginate
from app.filters.item_filters import ItemQuery
from app.infrastructure.memory.text import contains
from app.models.item import Item


class ItemMemoryRepository:
    def __init__(self) -> None:
        self._data: dict[int, Item] = {}
        self._next_id = 1

    def get(self, item_id: int) -> Item | None:
        item = self._data.get(item_id)
        return replace(item) if item is not None else None

    def get_many(self, item_ids: Iterable[int]) -> list[Item]:
        return [replace(self._data[i]) for i in item_ids if i in self._data]

    def find_by_asset_tag(self, asset_tag: str) -> Item | None:
        return self._find(lambda item: item.asset_tag == asset_tag)

    def find_by_barcode(self, barcode: str) -> Item | None:
        return self._find(lambda item: item.barcode == barcode)

    def list(self, query: ItemQuery, *, on_loan: set[int]) -> PageSlice[Item]:
        def matches(item: Item) -> bool:
            if query.text is not None and not any(
                contains(value, query.text) for value in (item.name, item.asset_tag, item.barcode)
            ):
                return False
            if query.item_type_id is not None and item.item_type_id != query.item_type_id:
                return False
            if query.shelf_id is not None and item.shelf_id != query.shelf_id:
                return False
            if query.operational_status is not None and (
                item.operational_status is not query.operational_status
            ):
                return False
            if query.condition is not None and item.current_condition is not query.condition:
                return False
            return not query.only_available or (item.is_lendable() and item.id not in on_loan)

        return paginate((replace(i) for i in self._data.values() if matches(i)), query)

    def add(self, item: Item) -> Item:
        stored = replace(item, id=self._next_id)
        self._next_id += 1
        self._data[stored.id] = stored
        return replace(stored)

    def update(self, item: Item) -> Item | None:
        if item.id not in self._data:
            return None
        self._data[item.id] = replace(item)
        return replace(item)

    def _find(self, matches: Callable[[Item], bool]) -> Item | None:
        for item in self._data.values():
            if matches(item):
                return replace(item)
        return None
