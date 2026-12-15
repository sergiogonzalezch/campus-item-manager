# ================================================================================================
# FILE: app/modules/items/repository.py
# LAYER: Repository · Contract   ·   PHASE: 1
# ------------------------------------------------------------------------------------------------
# PURPOSE
#   Access contract for items.
#
# WHAT GOES HERE
#   - Protocol with: get(id), get_many(ids), find_by_asset_tag, find_by_barcode,
#     list(filters, pagination) -> (items, total), add, update.
#   - F4: lock_by_ids(ids) for the transactional checkout (used from F6).
#   - has_pending_checkout(id): answered by the loans repository; declare it here only if the
#     design requires it (decide in lesson 4).
#
# HOW TO BUILD IT (in this order)
#   1. Write only the signatures.
#
# WHAT DOES NOT GO HERE
#   - Implementations.
#
# REFERENCES
#   Workbook S8 L7 · PT §8 (ArticuloRepository)
# ================================================================================================
