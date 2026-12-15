# ================================================================================================
# FILE: app/modules/borrowers/filters.py
# LAYER: Filters   ·   PHASE: 2
# ------------------------------------------------------------------------------------------------
# PURPOSE
#   Search parameters of the list, injectable with Depends().
#
# WHAT GOES HERE
#   - BorrowerFilters: text (name or institutional_id, at least 2 characters), type, active.
#   - Built from the query params and handed to the repository.
#
# HOW TO BUILD IT (in this order)
#   1. Define the class with optional values.
#   2. Use it with Depends() in the router and pass it to the service.
#
# WHAT DOES NOT GO HERE
#   - Pagination (it lives in core/pagination.py).
#   - Data access.
#
# REFERENCES
#   Workbook S6 L6 (TaskFilterParams) · PT §14
# ================================================================================================
