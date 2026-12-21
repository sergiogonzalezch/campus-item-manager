"""Inventory routes. Thin: receive, call the service, return (CL-3)."""

from fastapi import APIRouter, status

from app.api.dependencies import ItemQueryDep, ItemServiceDep
from app.api.v1.responses import errors
from app.schemas.item_schemas import ItemCreate, ItemPage, ItemResponse, ItemUpdate

router = APIRouter(prefix="/items", tags=["Items"])


@router.get(
    "",
    response_model=ItemPage,
    summary="Buscar artículos",
    description="only_available=true deja solo lo que se puede prestar ahora: activo, sin daño "
    "y sin un préstamo pendiente (el selector de la entrega).",
    responses=errors(),
)
def list_items(query: ItemQueryDep, service: ItemServiceDep) -> ItemPage:
    return ItemPage.from_domain(service.list(query))


@router.get(
    "/{item_id}",
    response_model=ItemResponse,
    summary="Consultar un artículo",
    responses=errors(404),
)
def get_item(item_id: int, service: ItemServiceDep) -> ItemResponse:
    return ItemResponse.from_domain(*service.get(item_id))


@router.post(
    "",
    response_model=ItemResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Registrar un artículo",
    description="Nace activo. El tipo y el anaquel deben existir y estar activos; la etiqueta y "
    "el código de barras, no estar en uso.",
    responses=errors(404, 409),
)
def create_item(data: ItemCreate, service: ItemServiceDep) -> ItemResponse:
    return ItemResponse.from_domain(*service.create(data))


@router.patch(
    "/{item_id}",
    response_model=ItemResponse,
    summary="Actualizar un artículo",
    description="Parcial. La condición no cambia mientras está prestado (409); marcarlo como "
    "dañado lo manda a revisión.",
    responses=errors(404, 409),
)
def update_item(item_id: int, data: ItemUpdate, service: ItemServiceDep) -> ItemResponse:
    return ItemResponse.from_domain(*service.update(item_id, data))
