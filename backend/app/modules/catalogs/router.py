# ================================================================================================
# FILE: app/modules/catalogs/router.py
# LAYER: Router   ·   PHASE: 1
# ------------------------------------------------------------------------------------------------
# PURPOSE
#   Expose the catalogs over HTTP.
#
# WHAT GOES HERE
#   - router = APIRouter(prefix='/catalogs', tags=['Catalogs']).
#   - GET /catalogs/{type} -> 200 with the list. {type} is the CatalogType enum from schemas.py
#     (an invalid value gives 422).
#   - F2: POST /catalogs/{type} -> 201, PATCH /catalogs/{type}/{id} -> 200.
#   - Every route receives the service with Depends() and contains no rules.
#
# HOW TO BUILD IT (in this order)
#   1. Define the router.
#   2. Write the GET route.
#   3. Delegate to the service and return with response_model.
#
# WHAT DOES NOT GO HERE
#   - Business rules.
#   - Direct access to the repository.
#
# REFERENCES
#   Workbook S6 L3 (Step 5: router)
# ================================================================================================
