"""Inventory routes. Thin: receive, call the service, return (CL-3)."""

from fastapi import APIRouter, status

from app.api.dependencies import ItemServiceDep
from app.modules.items.schemas import ItemCreate, ItemResponse, ItemUpdate

router = APIRouter(prefix="/items", tags=["Items"])


@router.get("", response_model=list[ItemResponse], summary="Listar artículos")
def list_items(service: ItemServiceDep) -> list[ItemResponse]:
    return [ItemResponse.from_domain(item, available) for item, available in service.list()]


@router.get("/{item_id}", response_model=ItemResponse, summary="Consultar un artículo")
def get_item(item_id: int, service: ItemServiceDep) -> ItemResponse:
    return ItemResponse.from_domain(*service.get(item_id))


@router.post(
    "",
    response_model=ItemResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Registrar un artículo",
)
def create_item(data: ItemCreate, service: ItemServiceDep) -> ItemResponse:
    return ItemResponse.from_domain(*service.create(data))


@router.patch("/{item_id}", response_model=ItemResponse, summary="Actualizar un artículo")
def update_item(item_id: int, data: ItemUpdate, service: ItemServiceDep) -> ItemResponse:
    return ItemResponse.from_domain(*service.update(item_id, data))
