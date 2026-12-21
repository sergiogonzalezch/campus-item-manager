"""HTTP layer of the catalogs: translate requests to service calls and models to responses.

No rules here: validation of {catalog_type} and of the bodies is FastAPI's (422), and
"not found", "duplicate" and "inactive" are the service's decisions.

The listing is shared by the four catalogs (the type is a path parameter). Writes have one
route per catalog, so each shows ITS body in OpenAPI and the generated frontend types; they
all call the same service methods. There is no DELETE: an entry is deactivated with
PATCH {"active": false} (RN-20).
"""

from fastapi import APIRouter, status

from app.api.dependencies import CatalogQueryDep, CatalogServiceDep
from app.api.v1.responses import errors
from app.enums.catalogs import CatalogType
from app.schemas.catalog_schemas import (
    AcademicProgramCreate,
    AcademicProgramResponse,
    AcademicProgramUpdate,
    CatalogPage,
    ItemTypeCreate,
    ItemTypeResponse,
    ItemTypeUpdate,
    ShelfCreate,
    ShelfResponse,
    ShelfUpdate,
    UsageLocationCreate,
    UsageLocationResponse,
    UsageLocationUpdate,
)

router = APIRouter(prefix="/catalogs", tags=["Catalogs"])

_CREATED = status.HTTP_201_CREATED


@router.get(
    "/{catalog_type}",
    response_model=CatalogPage,
    summary="Listar un catálogo",
    description="Por defecto solo las entradas activas, que son las que ofrecen los formularios.",
    responses=errors(),
)
def list_catalog(
    catalog_type: CatalogType, query: CatalogQueryDep, service: CatalogServiceDep
) -> CatalogPage:
    return CatalogPage.from_domain(catalog_type, service.list(catalog_type, query))


# ----------------------------------------------------------------------------- item types
@router.post(
    "/item-types", status_code=_CREATED, summary="Crear un tipo de artículo", responses=errors(409)
)
def create_item_type(data: ItemTypeCreate, service: CatalogServiceDep) -> ItemTypeResponse:
    return ItemTypeResponse.model_validate(service.create(CatalogType.ITEM_TYPES, data))


@router.patch(
    "/item-types/{catalog_id}",
    summary="Editar o desactivar un tipo de artículo",
    responses=errors(404, 409),
)
def update_item_type(
    catalog_id: int, data: ItemTypeUpdate, service: CatalogServiceDep
) -> ItemTypeResponse:
    entity = service.update(CatalogType.ITEM_TYPES, catalog_id, data)
    return ItemTypeResponse.model_validate(entity)


# ----------------------------------------------------------------------------- shelves
@router.post("/shelves", status_code=_CREATED, summary="Crear un anaquel", responses=errors(409))
def create_shelf(data: ShelfCreate, service: CatalogServiceDep) -> ShelfResponse:
    return ShelfResponse.model_validate(service.create(CatalogType.SHELVES, data))


@router.patch(
    "/shelves/{catalog_id}", summary="Editar o desactivar un anaquel", responses=errors(404, 409)
)
def update_shelf(catalog_id: int, data: ShelfUpdate, service: CatalogServiceDep) -> ShelfResponse:
    return ShelfResponse.model_validate(service.update(CatalogType.SHELVES, catalog_id, data))


# ----------------------------------------------------------------------------- usage locations
@router.post(
    "/locations", status_code=_CREATED, summary="Crear una ubicación de uso", responses=errors(409)
)
def create_location(data: UsageLocationCreate, service: CatalogServiceDep) -> UsageLocationResponse:
    return UsageLocationResponse.model_validate(service.create(CatalogType.LOCATIONS, data))


@router.patch(
    "/locations/{catalog_id}",
    summary="Editar o desactivar una ubicación de uso",
    responses=errors(404, 409),
)
def update_location(
    catalog_id: int, data: UsageLocationUpdate, service: CatalogServiceDep
) -> UsageLocationResponse:
    entity = service.update(CatalogType.LOCATIONS, catalog_id, data)
    return UsageLocationResponse.model_validate(entity)


# ----------------------------------------------------------------------------- programs
@router.post(
    "/programs", status_code=_CREATED, summary="Crear un programa educativo", responses=errors(409)
)
def create_program(
    data: AcademicProgramCreate, service: CatalogServiceDep
) -> AcademicProgramResponse:
    return AcademicProgramResponse.model_validate(service.create(CatalogType.PROGRAMS, data))


@router.patch(
    "/programs/{catalog_id}",
    summary="Editar o desactivar un programa educativo",
    responses=errors(404, 409),
)
def update_program(
    catalog_id: int, data: AcademicProgramUpdate, service: CatalogServiceDep
) -> AcademicProgramResponse:
    entity = service.update(CatalogType.PROGRAMS, catalog_id, data)
    return AcademicProgramResponse.model_validate(entity)
