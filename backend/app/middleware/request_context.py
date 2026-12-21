"""Context of every request: correlation ID, processing time and one log line (PT §14).

- An incoming X-Request-ID is kept when it looks like an ID (letters, digits, . _ -, up to 64
  characters), so a trace can cross the frontend and the backend; anything else is replaced
  by a new UUID: the value ends up in logs and must not be able to forge lines.
- The ID is stored in request.state, where core/error_handlers.py reads it for the body.
- The response carries X-Request-ID and X-Process-Time (milliseconds). main.py exposes both
  through CORS so the frontend can read them.
- One log line per request: method, path, status, duration and ID. 5xx is ERROR, 4xx is
  WARNING, the rest INFO. Never bodies, query strings, cookies or headers: they can hold
  personal data or credentials.

No authentication and no business rules here.
"""

import logging
import re
import time
import uuid
from collections.abc import Awaitable, Callable

from starlette.requests import Request
from starlette.responses import Response

from app.core.correlation import PROCESS_TIME_HEADER, REQUEST_ID_HEADER

logger = logging.getLogger("cim.request")

_VALID_REQUEST_ID = re.compile(r"[A-Za-z0-9._-]{1,64}")

type CallNext = Callable[[Request], Awaitable[Response]]


def _correlation_id(request: Request) -> str:
    incoming = request.headers.get(REQUEST_ID_HEADER)
    if incoming and _VALID_REQUEST_ID.fullmatch(incoming):
        return incoming
    return str(uuid.uuid4())


async def request_context(request: Request, call_next: CallNext) -> Response:
    correlation_id = _correlation_id(request)
    request.state.correlation_id = correlation_id
    start = time.perf_counter()
    try:
        response = await call_next(request)
    except Exception:
        # An unhandled error: the 500 handler answers (with the ID header); log the timing
        # here and let it go on.
        _log(request, 500, start, correlation_id)
        raise
    response.headers[REQUEST_ID_HEADER] = correlation_id
    response.headers[PROCESS_TIME_HEADER] = f"{_elapsed_ms(start):.2f}"
    _log(request, response.status_code, start, correlation_id)
    return response


def _elapsed_ms(start: float) -> float:
    return (time.perf_counter() - start) * 1000


def _log(request: Request, status_code: int, start: float, correlation_id: str) -> None:
    level = (
        logging.ERROR
        if status_code >= 500
        else logging.WARNING
        if status_code >= 400
        else logging.INFO
    )
    logger.log(
        level,
        "%s %s %s %.2fms id=%s",
        request.method,
        request.url.path,
        status_code,
        _elapsed_ms(start),
        correlation_id,
    )
