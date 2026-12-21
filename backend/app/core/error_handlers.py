"""Turn errors into HTTP responses in ONE place (diagram SQ-4). main.py calls register_handlers().

Routes and services never build error responses and never `try/except` to do it: an exception
bubbles up and the matching handler here answers.

Response format (PT §14, part of the contract with the frontend):

    {"detail": "<message in Spanish>", "error_code": "DUPLICATE", "status_code": 409,
     "correlation_id": "<X-Request-ID>", "details": {...}}        # details only when present

- DomainError (404, 409, 422 of the business): one handler for the whole hierarchy; status and
  code come from the exception class.
- HTTPException (route not found, method not allowed): same format, code from the status name.
- RequestValidationError (422 of Pydantic): FastAPI's standard format is KEPT (a list in
  `detail`), only `correlation_id` is added.
- Any other exception: 500 with a generic message. The traceback goes to the log, never to the
  client.
"""

import logging
from http import HTTPStatus

from fastapi import FastAPI, Request
from fastapi.encoders import jsonable_encoder
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.core.correlation import REQUEST_ID_HEADER, get_correlation_id
from app.core.exceptions import DomainError

logger = logging.getLogger("cim.errors")

INTERNAL_ERROR_MESSAGE = "Ocurrió un error inesperado. Si persiste, reporta el ID de correlación."

# Starlette's default messages are English ("Not Found"); the client shows Spanish ones.
_HTTP_MESSAGES: dict[int, str] = {
    404: "No existe la ruta solicitada",
    405: "Método no permitido en esta ruta",
}


def error_body(
    request: Request,
    *,
    detail: str,
    error_code: str,
    status_code: int,
    details: dict[str, object] | None = None,
) -> dict[str, object]:
    """The single error format. Public so the OpenAPI examples can reuse it."""
    body: dict[str, object] = {
        "detail": detail,
        "error_code": error_code,
        "status_code": status_code,
        "correlation_id": get_correlation_id(request),
    }
    if details:
        body["details"] = details
    return body


def handle_domain_error(request: Request, exc: Exception) -> JSONResponse:
    assert isinstance(exc, DomainError)  # registered for DomainError only
    return JSONResponse(
        status_code=exc.http_status,
        content=jsonable_encoder(
            error_body(
                request,
                detail=exc.message,
                error_code=exc.error_code,
                status_code=exc.http_status,
                details=exc.details,
            )
        ),
    )


def handle_http_exception(request: Request, exc: Exception) -> JSONResponse:
    assert isinstance(exc, StarletteHTTPException)
    # "Not Found" -> NOT_FOUND, "Method Not Allowed" -> METHOD_NOT_ALLOWED.
    known = exc.status_code in HTTPStatus
    code = HTTPStatus(exc.status_code).name if known else "HTTP_ERROR"
    # Replace only Starlette's DEFAULT phrase; a message someone wrote on purpose is kept.
    default_phrase = HTTPStatus(exc.status_code).phrase if known else None
    detail = str(exc.detail)
    if detail == default_phrase:
        detail = _HTTP_MESSAGES.get(exc.status_code, detail)
    return JSONResponse(
        status_code=exc.status_code,
        content=error_body(request, detail=detail, error_code=code, status_code=exc.status_code),
        headers=exc.headers,
    )


def handle_validation_error(request: Request, exc: Exception) -> JSONResponse:
    assert isinstance(exc, RequestValidationError)
    # FastAPI's own shape, so tools and the frontend parse the field errors as usual.
    return JSONResponse(
        status_code=422,
        content={
            "detail": jsonable_encoder(exc.errors()),
            "correlation_id": get_correlation_id(request),
        },
    )


def handle_unexpected_error(request: Request, exc: Exception) -> JSONResponse:
    correlation_id = get_correlation_id(request)
    logger.exception("Unhandled error (correlation_id=%s)", correlation_id, exc_info=exc)
    # This answer is built outside the middleware chain, so the ID header is added here.
    headers = {REQUEST_ID_HEADER: correlation_id} if correlation_id else None
    return JSONResponse(
        status_code=500,
        content=error_body(
            request,
            detail=INTERNAL_ERROR_MESSAGE,
            error_code="INTERNAL_ERROR",
            status_code=500,
        ),
        headers=headers,
    )


def register_handlers(app: FastAPI) -> None:
    """Register every handler on the app. Called once from main.py."""
    app.add_exception_handler(DomainError, handle_domain_error)
    app.add_exception_handler(StarletteHTTPException, handle_http_exception)
    app.add_exception_handler(RequestValidationError, handle_validation_error)
    app.add_exception_handler(Exception, handle_unexpected_error)
