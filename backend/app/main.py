"""Builds the FastAPI application. It is the only file that knows every other one.

Changes in: F2 (handlers and middleware), F4/F6 (lifespan).
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from app.api.v1.router import api_router
from app.core.config import settings
from app.core.error_handlers import register_handlers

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

# One place turns every error into the PT §14 format (core/error_handlers.py).
register_handlers(app)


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
