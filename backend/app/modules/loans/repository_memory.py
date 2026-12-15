# ================================================================================================
# FILE: app/modules/loans/repository_memory.py
# LAYER: Repository · Memory   ·   PHASE: 1
# ------------------------------------------------------------------------------------------------
# PURPOSE
#   In-memory implementation of loans.
#
# WHAT GOES HERE
#   - Dictionary id -> Loan, an ID counter and one for loan events.
#   - has_pending_checkout walks the loan items without a return date.
#   - save replaces the whole object at once (no intermediate states).
#
# HOW TO BUILD IT (in this order)
#   1. Implement the contract.
#   2. Return None when something does not exist.
#
# WHAT DOES NOT GO HERE
#   - Domain errors.
#
# REFERENCES
#   Workbook S6 L3
# ================================================================================================
