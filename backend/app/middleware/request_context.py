# ================================================================================================
# FILE: app/middleware/request_context.py
# LAYER: Middleware   ·   PHASE: 2  (changes in: F11 (structured logs))
# ------------------------------------------------------------------------------------------------
# PURPOSE
#   Give every request its context: correlation ID, processing time and one log line.
#
# WHAT GOES HERE
#   - If the request carries X-Request-ID it is kept; otherwise a new one is generated.
#   - The ID is stored in the request state so the error handlers can read it.
#   - The response returns X-Request-ID and X-Process-Time.
#   - One log line per request: method, path, status and duration. Level depends on the status.
#   - In main.py, CORS exposes those two headers (expose_headers).
#
# HOW TO BUILD IT (in this order)
#   1. Write the middleware as a function with FastAPI's decorator or as a class, as in Week 5.
#   2. Measure the time before and after calling the next link in the chain.
#   3. Never log request bodies, cookies or passwords.
#
# WHAT DOES NOT GO HERE
#   - Authentication or authorization.
#   - Business rules.
#
# REFERENCES
#   Workbook S5 L6 and S6 L7 · PT §14 (correlation ID)
# ================================================================================================
