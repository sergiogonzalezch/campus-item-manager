# ================================================================================================
# FILE: app/modules/borrowers/router.py
# LAYER: Router   ·   PHASE: 1
# ------------------------------------------------------------------------------------------------
# PURPOSE
#   Borrower routes.
#
# WHAT GOES HERE
#   - router = APIRouter(prefix='/borrowers', tags=['Borrowers']).
#   - GET '' -> 200 list (F2: with filters and pagination). GET '/{id}' -> 200 or 404.
#   - POST '' -> 201, 409 (duplicate institutional_id) or 422. PATCH '/{id}' -> 200, 404 or 422.
#   - All of them with response_model and the service through Depends().
#
# HOW TO BUILD IT (in this order)
#   1. Define the router.
#   2. Write the read routes, then POST, then PATCH.
#   3. Document the possible responses with responses= in F2.
#
# WHAT DOES NOT GO HERE
#   - Business rules.
#   - Repository access.
#
# REFERENCES
#   Workbook S6 L3 (Step 5)
# ================================================================================================
