"""Borrower routes. No rules here: the service decides, the router translates (CL-3)."""

from fastapi import APIRouter, status

from app.api.dependencies import BorrowerQueryDep, BorrowerServiceDep
from app.api.v1.responses import errors
from app.schemas.borrower_schemas import (
    BorrowerCreate,
    BorrowerPage,
    BorrowerResponse,
    BorrowerUpdate,
)

router = APIRouter(prefix="/borrowers", tags=["Borrowers"])


@router.get(
    "",
    response_model=BorrowerPage,
    summary="Buscar prestatarios",
    description="text busca en la matrícula y en el nombre completo, sin distinguir mayúsculas "
    "ni acentos.",
    responses=errors(),
)
def list_borrowers(query: BorrowerQueryDep, service: BorrowerServiceDep) -> BorrowerPage:
    return BorrowerPage.from_domain(service.list(query))


@router.get(
    "/{borrower_id}",
    response_model=BorrowerResponse,
    summary="Consultar un prestatario",
    responses=errors(404),
)
def get_borrower(borrower_id: int, service: BorrowerServiceDep) -> BorrowerResponse:
    return BorrowerResponse.from_domain(*service.get(borrower_id))


@router.post(
    "",
    response_model=BorrowerResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Registrar un prestatario con su persona",
    description="La matrícula y el correo son únicos; el programa, si se envía, debe existir y "
    "estar activo. El personal administrativo no lleva programa.",
    responses=errors(404, 409),
)
def create_borrower(data: BorrowerCreate, service: BorrowerServiceDep) -> BorrowerResponse:
    return BorrowerResponse.from_domain(*service.create(data))


@router.patch(
    "/{borrower_id}",
    response_model=BorrowerResponse,
    summary="Actualizar o desactivar un prestatario",
    description='Parcial. {"active": false} lo desactiva: no se borra y ya no recibe préstamos.',
    responses=errors(404, 409, business_rule=True),
)
def update_borrower(
    borrower_id: int, data: BorrowerUpdate, service: BorrowerServiceDep
) -> BorrowerResponse:
    return BorrowerResponse.from_domain(*service.update(borrower_id, data))
