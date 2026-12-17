# ================================================================================================
# FILE: app/modules/loans/filters.py
# LAYER: Filters   ·   PHASE: 2
# ------------------------------------------------------------------------------------------------
# PURPOSE
#   Search parameters of loans.
#
# WHAT GOES HERE
#   - LoanFilters: status, borrower_id, location_id, date_from and date_to (start included, end
#     excluded), only_pending, only_overdue.
#
# HOW TO BUILD IT (in this order)
#   1. Define the class with optional values and check that date_from is before date_to.
#   2. Use it with Depends() in the router.
#
# WHAT DOES NOT GO HERE
#   - Pagination.
#   - Data access.
#
# REFERENCES
#   Workbook S6 L6 · PT §12 (intervals) and §14
# ================================================================================================
