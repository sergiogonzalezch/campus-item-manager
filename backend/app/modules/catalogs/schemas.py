# ================================================================================================
# FILE: app/modules/catalogs/schemas.py
# LAYER: Schema   ·   PHASE: 1
# ------------------------------------------------------------------------------------------------
# PURPOSE
#   Input and output contracts of the catalogs.
#
# WHAT GOES HERE
#   - Uses CatalogType from enums.py for the path (moved there: the repository needs it too).
#   - CatalogBase: main text (name or code) and optional description.
#   - CatalogInDB(Base): adds id and active. CatalogResponse(InDB): what the client sees. See
#     diagram CL-9.
#   - F2: CatalogCreate(Base) and CatalogUpdate (optional fields, including active), with max
#     lengths and extra='forbid'.
#
# HOW TO BUILD IT (in this order)
#   1. Define the common response.
#   2. In F2 add the input schemas.
#
# WHAT DOES NOT GO HERE
#   - Uniqueness rules (they belong in the service).
#
# REFERENCES
#   Workbook S6 L3 (models) and L5 (validation)
# ================================================================================================
