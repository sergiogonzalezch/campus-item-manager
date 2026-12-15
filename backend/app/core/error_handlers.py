# ================================================================================================
# FILE: app/core/error_handlers.py
# LAYER: Core · Translation to HTTP   ·   PHASE: 2  (changes in: F5 (401 and 403) and F11 (429))
# ------------------------------------------------------------------------------------------------
# PURPOSE
#   Turn domain errors into HTTP responses in a single place. Routers and services do not do
#   this work.
#
# WHAT GOES HERE
#   - A register_handlers(app) function that main.py calls once.
#   - One handler for DomainError that uses the exception's status and code. A single handler
#     catches every subclass.
#   - Single response format: detail, error_code, status_code and correlation_id (PT §14).
#   - FastAPI's 422 validation errors keep their standard format; only the correlation_id may be
#     added.
#
# HOW TO BUILD IT (in this order)
#   1. Read the correlation ID from the request state (the middleware puts it there).
#   2. Build the JSON response with the exception's status.
#   3. Register the handler on the app inside register_handlers.
#   4. Move the F1 handler that lives in main.py here.
#
# WHAT DOES NOT GO HERE
#   - Business logic.
#   - One handler per exception type (the hierarchy exists to avoid that).
#
# REFERENCES
#   Workbook S6 L6 · PT §14
# ================================================================================================
