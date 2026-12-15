# ================================================================================================
# FILE: app/modules/loans/router.py
# LAYER: Router   ·   PHASE: 1
# ------------------------------------------------------------------------------------------------
# PURPOSE
#   Loan routes.
#
# WHAT GOES HERE
#   - router = APIRouter(prefix='/loans', tags=['Loans']).
#   - GET '' -> 200 (F2: filters and pagination). GET '/{id}' -> 200 or 404.
#   - POST '' -> 201 with the loan; 404 if something referenced does not exist; 409 if an item is
#     not available; 422 if the body is invalid.
#   - POST '/{id}/returns' -> 200 with the updated loan; 404, 409 (already returned) or 422.
#   - The operator comes from Depends(get_current_operator) and is passed to the service.
#   - F9: GET '/{id}/receipt'.
#
# HOW TO BUILD IT (in this order)
#   1. Define the router.
#   2. Write the read routes, then POST, then returns.
#   3. Document the possible errors of every route with responses= in F2.
#
# WHAT DOES NOT GO HERE
#   - Business rules.
#   - Computing statuses or dates.
#
# REFERENCES
#   Workbook S6 L3 and L4 · PT §14, §14.1, §14.2
# ================================================================================================
