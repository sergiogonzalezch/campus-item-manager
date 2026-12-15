"""The item: one identifiable physical unit (PT §5.1, §7; RN-05, RN-28)."""

from dataclasses import dataclass
from datetime import datetime

from app.modules.items.enums import ItemCondition, OperationalStatus


@dataclass(kw_only=True)
class Item:
    id: int = 0
    item_type_id: int
    shelf_id: int
    name: str
    asset_tag: str
    serial_number: str | None = None
    barcode: str
    description: str
    image_key: str | None = None
    operational_status: OperationalStatus = OperationalStatus.ACTIVE
    current_condition: ItemCondition
    registered_at: datetime

    def is_lendable(self) -> bool:
        return (
            self.operational_status is OperationalStatus.ACTIVE
            and self.current_condition is not ItemCondition.DAMAGED
        )
