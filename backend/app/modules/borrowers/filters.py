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
#   1. Define a Pydantic model (BaseModel, extra="forbid") with optional fields.
#   2. Receive it in the router as Annotated[BorrowerFilters, Query()] and pass it to the
#      service. No FastAPI import here (decision D-17; verify it with pagination first).
#
# WHAT DOES NOT GO HERE
#   - Pagination (it lives in core/pagination.py).
#   - Data access.
#
# REFERENCES
#   Workbook S6 L6 (TaskFilterParams) · PT §14
# ================================================================================================
