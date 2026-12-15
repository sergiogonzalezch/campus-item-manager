# ================================================================================================
# FILE: app/modules/items/models.py
# LAYER: Model   ·   PHASE: 1  (changes in: F4 (SQLAlchemy base class))
# ------------------------------------------------------------------------------------------------
# PURPOSE
#   The item: one identifiable physical unit.
#
# WHAT GOES HERE
#   - Item: id, item_type_id, shelf_id, name, asset_tag (unique), serial_number (optional),
#     barcode (unique), description, image_key (optional), operational_status,
#     current_condition, registered_at.
#   - 'name' is not in the ER of PT §7 but it is in PT §14.3: it is included and confirmed in
#     Phase 3 (see docs/Instruction.md §10).
#   - Simple domain methods, without data access: is_lendable() based on status and condition.
#
# HOW TO BUILD IT (in this order)
#   1. Define the dataclass.
#   2. Write the lendability method with rules RN-05 and RN-28 (under review, retired or damaged
#      items are not lent).
#
# WHAT DOES NOT GO HERE
#   - Knowing whether there is a pending checkout (that depends on loans; the service resolves
#     it).
#
# REFERENCES
#   PT §5.1, §7, §14.3 · RN-05, RN-28
# ================================================================================================
