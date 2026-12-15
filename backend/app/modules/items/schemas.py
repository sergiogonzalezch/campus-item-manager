# ================================================================================================
# FILE: app/modules/items/schemas.py
# LAYER: Schema   ·   PHASE: 1
# ------------------------------------------------------------------------------------------------
# PURPOSE
#   Input and output contracts of the inventory.
#
# WHAT GOES HERE
#   - ItemBase: name (up to 90), asset_tag (up to 30), serial_number (up to 50, optional),
#     barcode (up to 50), description (up to 500), item_type_id, shelf_id.
#   - ItemCreate(Base): adds current_condition.
#   - ItemUpdate: everything optional. No operational_status (retirement is another flow, F6).
#   - ItemInDB(Base): adds id, operational_status, current_condition, image_key and
#     registered_at.
#   - ItemResponse(InDB): adds the computed 'available' (PT §5.1). See diagram CL-7.
#   - F2: ItemPage.
#
# HOW TO BUILD IT (in this order)
#   1. Define the schemas with the limits of PT §14.3.
#   2. Reject undeclared fields (extra='forbid').
#   3. No input schema accepts id, operational_status or registered_at.
#
# WHAT DOES NOT GO HERE
#   - Rules that query data.
#
# REFERENCES
#   Workbook S5 L2 and L3, S6 L5 · PT §14.3
# ================================================================================================
