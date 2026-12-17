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
#   1. Define a Pydantic model (BaseModel, extra="forbid") with optional fields.
#   2. Receive it in the router as Annotated[ItemFilters, Query()] and pass it to the
#      service. No FastAPI import here (decision D-17; verify it with pagination first).
#
# WHAT DOES NOT GO HERE
#   - Pagination.
#   - Data access.
#
# REFERENCES
#   Workbook S6 L6 · PT §9.4 (equipment selector)
# ================================================================================================
