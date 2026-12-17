"""HTTP layer of the catalogs: translate requests to service calls and models to responses.

No rules here: validation of {catalog_type} is FastAPI's (invalid value -> 422) and the
"not found" decision is the service's.
"""

from fastapi import APIRouter, Query

from app.api.dependencies import CatalogServiceDep
from app.modules.catalogs.enums import CatalogType
from app.modules.catalogs.schemas import RESPONSE_BY_TYPE, CatalogResponse

router = APIRouter(prefix="/catalogs", tags=["Catalogs"])


@router.get(
    "/{catalog_type}",
    response_model=list[CatalogResponse],
    summary="Listar las entradas de un catálogo",
)
def list_catalog(
    catalog_type: CatalogType,
    service: CatalogServiceDep,
    only_active: bool = Query(True, description="Solo las entradas activas."),
) -> list[CatalogResponse]:
    response_class = RESPONSE_BY_TYPE[catalog_type]
    return [
        response_class.model_validate(entity) for entity in service.list(catalog_type, only_active)
    ]
