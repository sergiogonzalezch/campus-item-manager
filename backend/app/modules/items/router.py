# ================================================================================================
# FILE: app/modules/items/router.py
# LAYER: Router   ·   PHASE: 1
# ------------------------------------------------------------------------------------------------
# PURPOSE
#   Inventory routes.
#
# WHAT GOES HERE
#   - router = APIRouter(prefix='/items', tags=['Items']).
#   - GET '' -> 200 (F2: filters and pagination). GET '/{id}' -> 200 or 404.
#   - POST '' -> 201, 404 (unknown item type or shelf), 409 (duplicate asset_tag or barcode) or
#     422.
#   - PATCH '/{id}' -> 200, 404, 409 or 422.
#   - F6: POST '/{id}/retirements', POST '/{id}/reactivations', POST '/{id}/image'.
#
# HOW TO BUILD IT (in this order)
#   1. Define the router.
#   2. Write the read routes, then POST, then PATCH.
#   3. Every route is thin: receive, call the service, return.
#
# WHAT DOES NOT GO HERE
#   - Business rules.
#
# REFERENCES
#   Workbook S6 L3 · PT §14
# ================================================================================================
