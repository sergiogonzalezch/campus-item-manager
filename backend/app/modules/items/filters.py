# ================================================================================================
# FILE: app/modules/items/filters.py
# LAYER: Filters   ·   PHASE: 2
# ------------------------------------------------------------------------------------------------
# PURPOSE
#   Search parameters of the inventory.
#
# WHAT GOES HERE
#   - ItemFilters: text (name, asset_tag or barcode), item_type_id, operational_status,
#     condition, only_available.
#
# HOW TO BUILD IT (in this order)
#   1. Define the class with optional values.
#   2. Use Depends() in the router and pass it to the service.
#
# WHAT DOES NOT GO HERE
#   - Pagination.
#   - Data access.
#
# REFERENCES
#   Workbook S6 L6 · PT §9.4 (equipment selector)
# ================================================================================================
