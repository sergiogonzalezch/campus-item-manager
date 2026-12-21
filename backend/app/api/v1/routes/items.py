"""Inventory routes. Thin: receive, call the service, return (CL-3)."""

from fastapi import APIRouter, status

from app.api.dependencies import ItemQueryDep, ItemServiceDep
from app.schemas.item_schemas import ItemCreate, ItemPage, ItemResponse, ItemUpdate

router = APIRouter(prefix="/items", tags=["Items"])


@router.get("", response_model=ItemPage, summary="Buscar artículos")
def list_items(query: ItemQueryDep, service: ItemServiceDep) -> ItemPage:
    return ItemPage.from_domain(service.list(query))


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
