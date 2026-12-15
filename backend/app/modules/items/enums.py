# ================================================================================================
# FILE: app/modules/items/enums.py
# LAYER: Enums   ·   PHASE: 1
# ------------------------------------------------------------------------------------------------
# PURPOSE
#   Closed values of the inventory.
#
# WHAT GOES HERE
#   - OperationalStatus: active, under_review, retired.
#   - ItemCondition: good, fair, damaged.
#   - ItemCondition is also used by the loans module: it is imported from here.
#
# HOW TO BUILD IT (in this order)
#   1. Define the enums as str, Enum.
#   2. Lowercase values; display labels (in Spanish) are screen-only.
#
# WHAT DOES NOT GO HERE
#   - Logic.
#
# REFERENCES
#   PT §5
# ================================================================================================
