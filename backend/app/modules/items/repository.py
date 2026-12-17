"""Item repository contract, plus the availability contract that the loans module fulfils.

PendingCheckoutReader is dependency inversion: items needs to know which items are on loan,
but items must not import loans (loans depends on items, not the other way around). So items
declares WHAT it needs here, and the loan repository satisfies it structurally; the wiring
in api/dependencies.py connects them.
"""

from collections.abc import Iterable, Sequence
from typing import Protocol

from app.modules.items.models import Item


class ItemRepository(Protocol):
    def get(self, item_id: int) -> Item | None: ...

    def get_many(self, item_ids: Iterable[int]) -> list[Item]:
        """The items that exist among item_ids; missing ids are simply absent."""
        ...

    def find_by_asset_tag(self, asset_tag: str) -> Item | None: ...

    def find_by_barcode(self, barcode: str) -> Item | None: ...

    def list(self) -> Sequence[Item]:
        """Every item in id order. F2: list(filters, pagination)."""
        ...

    def add(self, item: Item) -> Item: ...

    def update(self, item: Item) -> Item | None: ...


class PendingCheckoutReader(Protocol):
    def items_with_pending_checkout(self, item_ids: Iterable[int]) -> set[int]:
        """The subset of item_ids that are checked out and not yet returned (RN-04)."""
        ...
