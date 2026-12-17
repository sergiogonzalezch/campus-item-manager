# ================================================================================================
# FILE: app/core/pagination.py
# LAYER: Core · Shared pagination   ·   PHASE: 2
# ------------------------------------------------------------------------------------------------
# PURPOSE
#   Define once how any list is paginated (DRY).
#
# WHAT GOES HERE
#   - PaginationParams: skip (0 or more) and limit (1 to 100, default 20), injectable with
#     Depends().
#   - Page[T]: generic container with items, total, skip and limit for list responses.
#   - A helper function to slice a list in memory (used by the in-memory repositories).
#
# HOW TO BUILD IT (in this order)
#   1. Define the parameters with declarative validation (Query with ge and le).
#      Whether it stays a Depends() class or joins the filters in one query model is
#      decided when D-17 is verified at the start of F2.
#   2. Define the generic page model.
#   3. Use it from the routers and repositories of every module; do not repeat skip and limit
#      anywhere else.
#
# WHAT DOES NOT GO HERE
#   - Knowledge of concrete entities (items, loans).
#   - Database queries.
#
# REFERENCES
#   Workbook S6 L6 (PaginationParams) · PT §14 (filters and pagination)
# ================================================================================================
