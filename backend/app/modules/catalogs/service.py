# ================================================================================================
# FILE: app/modules/catalogs/service.py
# LAYER: Service   ·   PHASE: 1  (changes in: F2 (writes))
# ------------------------------------------------------------------------------------------------
# PURPOSE
#   Catalog rules: list, get, create, update and deactivate.
#
# WHAT GOES HERE
#   - CatalogService receives the repository through its constructor.
#   - list(type, only_active), get(type, id) -> raises NotFoundError if it does not exist.
#   - F2: create(type, data) -> DuplicateError if the unique value already exists. update and
#     deactivate -> InUseError if records use it (RN-20).
#   - One single service for the four catalogs (DRY): the type is a parameter.
#
# HOW TO BUILD IT (in this order)
#   1. Write list and get.
#   2. In F2 add create, update and deactivate with their errors.
#
# WHAT DOES NOT GO HERE
#   - Importing FastAPI.
#   - Knowing how the data is stored.
#
# REFERENCES
#   RN-20 · Workbook S6 L4
# ================================================================================================
