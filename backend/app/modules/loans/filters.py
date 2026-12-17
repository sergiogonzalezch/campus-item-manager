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
#   1. Define a Pydantic model (BaseModel, extra="forbid") with optional fields;
#      a model validator checks that date_from is before date_to.
#   2. Receive it in the router as Annotated[LoanFilters, Query()] and pass it to the
#      service. No FastAPI import here (decision D-17; verify it with pagination first).
#
# WHAT DOES NOT GO HERE
#   - Pagination.
#   - Data access.
#
# REFERENCES
#   Workbook S6 L6 · PT §12 (intervals) and §14
# ================================================================================================
