"""Item repository contract, plus the availability contract that the loans module fulfils.

PendingCheckoutReader is dependency inversion: items needs to know which items are on loan,
but items must not import loans (loans depends on items, not the other way around). So items
declares WHAT it needs here, and the loan repository satisfies it structurally; the wiring
in api/dependencies.py connects them.
"""

from collections.abc import Iterable
from typing import Protocol

from app.core.pagination import PageSlice
from app.filters.item_filters import ItemQuery
from app.models.item import Item


class ItemRepository(Protocol):
    def get(self, item_id: int) -> Item | None: ...

    def get_many(self, item_ids: Iterable[int]) -> list[Item]:
        """The items that exist among item_ids; missing ids are simply absent."""
        ...

    def find_by_asset_tag(self, asset_tag: str) -> Item | None: ...

    def find_by_barcode(self, barcode: str) -> Item | None: ...

    def list(self, query: ItemQuery, *, on_loan: set[int]) -> PageSlice[Item]:
        """One page of items in id order, with the total that matched the filters.

        `only_available` keeps lendable items whose id is NOT in `on_loan` (the service gets
        those ids from the PendingCheckoutReader: loans are not this repository's data).
        """
        ...

    def add(self, item: Item) -> Item: ...

    def update(self, item: Item) -> Item | None: ...


class PendingCheckoutReader(Protocol):
    def items_with_pending_checkout(self, item_ids: Iterable[int]) -> set[int]:
        """The subset of item_ids that are checked out and not yet returned (RN-04)."""
        ...

    def pending_item_ids(self) -> set[int]:
        """Every item id that is checked out and not yet returned (for `only_available`)."""
        ...
