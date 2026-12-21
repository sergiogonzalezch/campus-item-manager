"""Inventory rules (RN-05, RN-11, RN-26, RN-27, RN-28).

Public reads return ItemWithAvailability = (Item, available). `available` needs to know which
items are on loan; that comes from PendingCheckoutReader (implemented by the loans module and
injected), so this module never imports loans.
"""

from collections.abc import Iterable, Sequence
from dataclasses import replace

from app.core.clock import utc_now
from app.core.exceptions import ConflictError, DuplicateError, NotFoundError
from app.core.pagination import PageSlice
from app.enums.catalogs import CatalogType
from app.enums.items import ItemCondition, OperationalStatus
from app.filters.item_filters import ItemQuery
from app.models.item import Item
from app.repositories.item_repository import ItemRepository, PendingCheckoutReader
from app.schemas.item_schemas import ItemCreate, ItemUpdate
from app.services.catalog_service import CatalogService

type ItemWithAvailability = tuple[Item, bool]


class ItemService:
    # Note: this class has a method called `list`, which hides the builtin `list` in the
    # annotations written after it. That is why they use Sequence.
    def __init__(
        self,
        repository: ItemRepository,
        pending_checkouts: PendingCheckoutReader,
        catalog_service: CatalogService,
    ) -> None:
        self._repository = repository
        self._pending = pending_checkouts
        self._catalog_service = catalog_service

    # ------------------------------------------------------------------------------- reads
    def get(self, item_id: int) -> ItemWithAvailability:
        item = self._get_item(item_id)
        return self._with_availability([item])[0]

    def list(self, query: ItemQuery) -> PageSlice[ItemWithAvailability]:
        # The loans are not the item repository's data: the ids on loan come from the loan
        # side, and only when the filter needs them.
        on_loan = self._pending.pending_item_ids() if query.only_available else set()
        page = self._repository.list(query, on_loan=on_loan)
        # One availability query for the whole page, not one per item (avoids N+1 in F4).
        return page.with_items(self._with_availability(page.items))

    # ------------------------------------------------------------------------------ writes
    def create(self, data: ItemCreate) -> ItemWithAvailability:
        # 1. Checks, all before writing.
        self._ensure_catalog_entry(CatalogType.ITEM_TYPES, data.item_type_id)
        self._ensure_catalog_entry(CatalogType.SHELVES, data.shelf_id)
        self._ensure_asset_tag_free(data.asset_tag)
        self._ensure_barcode_free(data.barcode)

        # 2. The SERVER decides status and registration date; the client cannot send them.
        item = Item(
            **data.model_dump(),
            image_key=None,
            operational_status=self._status_for(data.current_condition),
            registered_at=utc_now(),
        )
        stored = self._repository.add(item)
        return stored, stored.is_lendable()  # a brand-new item cannot be on loan

    def update(self, item_id: int, data: ItemUpdate) -> ItemWithAvailability:
        current = self._get_item(item_id)
        changes = data.model_dump(exclude_unset=True)
        target = replace(current, **changes)

        # RN-27: while the item is out, its condition is only changed by the RETURN flow.
        if target.current_condition != current.current_condition and self._is_on_loan(item_id):
            raise ConflictError(
                "No se puede cambiar la condición de un artículo prestado",
                details={"item_id": item_id},
            )
        if target.item_type_id != current.item_type_id:
            self._ensure_catalog_entry(CatalogType.ITEM_TYPES, target.item_type_id)
        if target.shelf_id != current.shelf_id:
            self._ensure_catalog_entry(CatalogType.SHELVES, target.shelf_id)
        if target.asset_tag != current.asset_tag:
            self._ensure_asset_tag_free(target.asset_tag)
        if target.barcode != current.barcode:
            self._ensure_barcode_free(target.barcode)

        # RN-28: becoming damaged sends it to review. Leaving review is a separate flow (F6),
        # so improving the condition does not reactivate it here.
        if target.current_condition is ItemCondition.DAMAGED:
            target = replace(target, operational_status=OperationalStatus.UNDER_REVIEW)

        return self._with_availability([self._save(target)])[0]

    # ------------------------------------------------------------ used by the loans module
    def get_many(self, item_ids: Iterable[int]) -> Sequence[Item]:
        """All the requested items, in request order; NotFoundError lists every missing id."""
        wanted = list(item_ids)
        found = {item.id: item for item in self._repository.get_many(wanted)}
        missing = [i for i in wanted if i not in found]
        if missing:
            raise NotFoundError("artículo", missing)
        return [found[i] for i in wanted]

    def apply_return_condition(self, item_id: int, condition: ItemCondition) -> Item:
        """RN-11: the item takes the condition it came back in; damaged -> under review.

        Only the loan service calls this, as part of a return, so RN-27 does not apply.
        """
        item = self._get_item(item_id)
        updated = replace(item, current_condition=condition)
        if condition is ItemCondition.DAMAGED:
            updated = replace(updated, operational_status=OperationalStatus.UNDER_REVIEW)
        return self._save(updated)

    # ----------------------------------------------------------------------------- helpers
    def _get_item(self, item_id: int) -> Item:
        item = self._repository.get(item_id)
        if item is None:
            raise NotFoundError("artículo", item_id)
        return item

    def _save(self, item: Item) -> Item:
        saved = self._repository.update(item)
        if saved is None:
            raise NotFoundError("artículo", item.id)
        return saved

    def _with_availability(self, items: Iterable[Item]) -> Sequence[ItemWithAvailability]:
        items = list(items)
        on_loan = self._pending.items_with_pending_checkout(item.id for item in items)
        return [(item, item.is_lendable() and item.id not in on_loan) for item in items]

    def _is_on_loan(self, item_id: int) -> bool:
        return item_id in self._pending.items_with_pending_checkout([item_id])

    @staticmethod
    def _status_for(condition: ItemCondition) -> OperationalStatus:
        # RN-28: an item registered as damaged starts under review, not lendable.
        if condition is ItemCondition.DAMAGED:
            return OperationalStatus.UNDER_REVIEW
        return OperationalStatus.ACTIVE

    def _ensure_catalog_entry(self, catalog_type: CatalogType, entry_id: int) -> None:
        # 404 if it does not exist, 409 if it was deactivated (RN-20: no new references).
        self._catalog_service.get_active(catalog_type, entry_id)

    def _ensure_asset_tag_free(self, asset_tag: str) -> None:
        if self._repository.find_by_asset_tag(asset_tag) is not None:
            raise DuplicateError(
                f"Ya existe un artículo con la etiqueta {asset_tag}",
                field="asset_tag",
                value=asset_tag,
            )

    def _ensure_barcode_free(self, barcode: str) -> None:
        if self._repository.find_by_barcode(barcode) is not None:
            raise DuplicateError(
                f"Ya existe un artículo con el código de barras {barcode}",
                field="barcode",
                value=barcode,
            )
