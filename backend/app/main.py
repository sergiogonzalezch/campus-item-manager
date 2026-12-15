"""Builds the FastAPI application. It is the only file that knows every other one.

Changes in: F2 (middleware and handlers in core/error_handlers.py), F4/F6 (lifespan).
"""

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel

from app.api.v1.router import api_router
from app.core.config import settings
from app.core.exceptions import DomainError

app = FastAPI(
    title=settings.app_name,
    version=settings.version,
    description="API del sistema de préstamos de equipo universitario.",
)

# Explicit origins: '*' is not allowed together with credentials.
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.exception_handler(DomainError)
def handle_domain_error(_request: Request, exc: DomainError) -> JSONResponse:
    """Translate any domain error to HTTP. Moves to core/error_handlers.py in F2."""
    content: dict[str, object] = {"detail": exc.message, "status_code": exc.http_status}
    if exc.details:
        content["details"] = exc.details
    return JSONResponse(status_code=exc.http_status, content=content)


class Health(BaseModel):
    """Health check response."""

    status: str
    app: str
    version: str
    environment: str


@app.get("/", response_model=Health, tags=["Health"])
def health_check() -> Health:
    """Confirm the API is up. It does not belong to any resource."""
    return Health(
        status="ok",
        app=settings.app_name,
        version=settings.version,
        environment=settings.environment,
    )


app.include_router(api_router, prefix=settings.api_prefix)
