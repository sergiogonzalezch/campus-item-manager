"""In-memory ItemRepository. Stores and returns copies (see catalogs/repository_memory.py)."""

from collections.abc import Callable, Iterable, Sequence
from dataclasses import replace

from app.modules.items.models import Item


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

    def list(self) -> Sequence[Item]:
        return [replace(item) for item in self._data.values()]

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
