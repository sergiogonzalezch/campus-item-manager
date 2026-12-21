"""Correlation ID: one identifier per request, shared by the middleware and the error handlers.

The middleware (app/middleware/request_context.py) stores it in `request.state`; the error
handlers read it back with get_correlation_id() so every error body carries it (PT §14).
"""

from starlette.requests import Request

REQUEST_ID_HEADER = "X-Request-ID"
PROCESS_TIME_HEADER = "X-Process-Time"


def get_correlation_id(request: Request) -> str | None:
    """The ID the middleware assigned, or None if the request never went through it."""
    return getattr(request.state, "correlation_id", None)
