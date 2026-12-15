"""Arma la aplicación FastAPI. Es el único archivo que conoce a todos los demás.

Cambia en: F2 (middleware y handlers en core/error_handlers.py), F4/F6 (lifespan).
"""

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel

from app.api.v1.router import api_router
from app.core.config import settings
from app.core.exceptions import ErrorDeDominio

app = FastAPI(
    title=settings.app_name,
    version=settings.version,
    description="API del sistema de préstamos de equipo universitario.",
)

# Orígenes explícitos: con credenciales no se permite '*'.
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.exception_handler(ErrorDeDominio)
def manejar_error_de_dominio(_request: Request, exc: ErrorDeDominio) -> JSONResponse:
    """Traduce cualquier error de dominio a HTTP. En F2 se mueve a core/error_handlers.py."""
    contenido: dict[str, object] = {"detail": exc.mensaje, "status_code": exc.estado_http}
    if exc.detalles:
        contenido["detalles"] = exc.detalles
    return JSONResponse(status_code=exc.estado_http, content=contenido)


class Salud(BaseModel):
    """Respuesta del health check."""

    estado: str
    app: str
    version: str
    entorno: str


@app.get("/", response_model=Salud, tags=["salud"])
def health_check() -> Salud:
    """Confirma que la API responde. No pertenece a ningún recurso."""
    return Salud(
        estado="ok",
        app=settings.app_name,
        version=settings.version,
        entorno=settings.entorno,
    )


app.include_router(api_router, prefix=settings.api_prefix)
