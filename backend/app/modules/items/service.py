# ================================================================================================
# FILE: app/modules/items/service.py
# LAYER: Service   ·   PHASE: 1
# ------------------------------------------------------------------------------------------------
# PURPOSE
#   Inventory rules.
#
# WHAT GOES HERE
#   - create(data): checks that the item type and shelf exist (NotFoundError); asset_tag and
#     barcode are unique (DuplicateError, RN-26); damaged condition -> status under_review
#     (RN-28).
#   - get(id), list(filters, pagination).
#   - update(id, data): only what was sent. If the item is on loan, changes to condition or
#     status are rejected (RN-27, ConflictError).
#   - An availability query method that the loan service uses through its contract (without
#     importing its router).
#   - F6: retire and reactivate with reason and history.
#
# HOW TO BUILD IT (in this order)
#   1. Write get and list.
#   2. Write create with its checks, one by one.
#   3. Write update with rule RN-27.
#
# WHAT DOES NOT GO HERE
#   - Importing FastAPI.
#   - Storing data (the repository does that).
#
# REFERENCES
#   RN-05, RN-26, RN-27, RN-28 · Workbook S6 L3, L4 and L5
# ================================================================================================
