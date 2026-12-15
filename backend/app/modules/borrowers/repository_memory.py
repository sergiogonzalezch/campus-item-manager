# ================================================================================================
# FILE: app/modules/borrowers/repository_memory.py
# LAYER: Repository · Memory   ·   PHASE: 1
# ------------------------------------------------------------------------------------------------
# PURPOSE
#   In-memory implementation.
#
# WHAT GOES HERE
#   - Dictionary id -> Borrower and a counter.
#   - Filtering by text, type and active over Python lists (F2).
#   - Filtered total computed before paginating.
#
# HOW TO BUILD IT (in this order)
#   1. Implement the contract methods.
#   2. In F1 list may return everything; in F2 it applies filters and pagination.
#
# WHAT DOES NOT GO HERE
#   - Domain errors.
#
# REFERENCES
#   Workbook S6 L3 and L6
# ================================================================================================
