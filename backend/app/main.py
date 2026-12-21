"""Builds the FastAPI application. It is the only file that knows every other one.

Changes in: F2 (handlers and middleware), F4/F6 (lifespan).
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.routing import APIRoute
from pydantic import BaseModel

from app.api.v1.router import api_router
from app.core.config import settings
from app.core.correlation import PROCESS_TIME_HEADER, REQUEST_ID_HEADER
from app.core.error_handlers import register_handlers
from app.core.logging_config import configure_logging
from app.middleware.request_context import request_context

configure_logging()


def _operation_id(route: APIRoute) -> str:
    return route.name


# Order and descriptions of the groups in Swagger.
OPENAPI_TAGS = [
    {"name": "Health", "description": "Estado del servicio."},
    {
        "name": "Catalogs",
        "description": "Tipos de artículo, anaqueles, ubicaciones de uso y programas educativos. "
        "No se borran: se desactivan.",
    },
    {"name": "Borrowers", "description": "Estudiantes, docentes y personal que reciben equipo."},
    {"name": "Items", "description": "Inventario y disponibilidad de cada artículo."},
    {"name": "Loans", "description": "Entregas y devoluciones."},
]

API_DESCRIPTION = """API del sistema de préstamos de equipo universitario.

**Errores.** Todos usan el formato `{detail, error_code, status_code, correlation_id}`. Los 422
de validación conservan el formato de FastAPI (`detail` es una lista) y agregan
`correlation_id`.

**Listados.** Responden `{items, total, skip, limit}`; `total` cuenta lo que cumple el filtro.
Un parámetro desconocido responde 422.

**Cabeceras.** Cada respuesta trae `X-Request-ID` (el mismo que `correlation_id`) y
`X-Process-Time` en milisegundos.
"""

app = FastAPI(
    title=settings.app_name,
    version=settings.version,
    description=API_DESCRIPTION,
    openapi_tags=OPENAPI_TAGS,
    # operationId = the function name (list_items, create_loan…), not FastAPI's long default:
    # the frontend's generated types use it (operations["list_items"]).
    generate_unique_id_function=_operation_id,
)

# Middleware order: the LAST one added runs FIRST. CORS goes outside, so it also answers the
# browser's preflight requests and adds its headers to every response.
app.middleware("http")(request_context)

# Explicit origins: '*' is not allowed together with credentials. expose_headers lets the
# frontend read the correlation ID (shown in error toasts) and the processing time.
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=[REQUEST_ID_HEADER, PROCESS_TIME_HEADER],
)

# One place turns every error into the PT §14 format (core/error_handlers.py).
register_handlers(app)


class Health(BaseModel):
    """Health check response."""

    status: str
    app: str
    version: str
    environment: str


@app.get("/", response_model=Health, tags=["Health"], summary="Estado del servicio")
def health_check() -> Health:
    """Confirm the API is up. It does not belong to any resource."""
    return Health(
        status="ok",
        app=settings.app_name,
        version=settings.version,
        environment=settings.environment,
    )


app.include_router(api_router, prefix=settings.api_prefix)
