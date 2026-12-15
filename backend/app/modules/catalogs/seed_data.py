# ================================================================================================
# FILE: app/modules/catalogs/seed_data.py
# LAYER: Data   ·   PHASE: 1
# ------------------------------------------------------------------------------------------------
# PURPOSE
#   Initial catalog data, kept apart from the code that uses it.
#
# WHAT GOES HERE
#   - Lists of item types (Laptop, Projector, Accessory, Monitor), shelves, usage locations
#     (building, area) and academic programs.
#   - They may be based on the v0.7 prototype data.
#
# HOW TO BUILD IT (in this order)
#   1. Write the lists as module-level constants.
#   2. In F4 the seeding script reuses these same lists (DRY).
#
# WHAT DOES NOT GO HERE
#   - Logic.
#
# REFERENCES
#   PT §5 · Prototype v0.7
# ================================================================================================
