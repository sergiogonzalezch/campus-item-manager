# ================================================================================================
# FILE: app/modules/catalogs/schemas.py
# LAYER: Schema   ·   PHASE: 1
# ------------------------------------------------------------------------------------------------
# PURPOSE
#   Input and output contracts of the catalogs.
#
# WHAT GOES HERE
#   - CatalogType(str, Enum) with the four catalog types accepted in the path (item-types,
#     shelves, locations, programs).
#   - CatalogBase: main text (name or code) and optional description.
#   - CatalogInDB(Base): adds id and active. CatalogResponse(InDB): what the client sees. See
#     diagram CL-9.
#   - F2: CatalogCreate(Base) and CatalogUpdate (optional fields, including active), with max
#     lengths and extra='forbid'.
#
# HOW TO BUILD IT (in this order)
#   1. Define the catalog type enum as str, Enum.
#   2. Define the common response.
#   3. In F2 add the input schemas.
#
# WHAT DOES NOT GO HERE
#   - Uniqueness rules (they belong in the service).
#
# REFERENCES
#   Workbook S6 L3 (models) and L5 (validation)
# ================================================================================================
