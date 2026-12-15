# ================================================================================================
# FILE: app/modules/items/repository_memory.py
# LAYER: Repository · Memory   ·   PHASE: 1
# ------------------------------------------------------------------------------------------------
# PURPOSE
#   In-memory implementation of the inventory.
#
# WHAT GOES HERE
#   - Dictionary id -> Item, a counter and simple indexes by asset_tag and by barcode.
#   - Filters and total in F2.
#
# HOW TO BUILD IT (in this order)
#   1. Implement the contract.
#   2. Return None when something does not exist.
#
# WHAT DOES NOT GO HERE
#   - Domain errors.
#
# REFERENCES
#   Workbook S6 L3
# ================================================================================================
