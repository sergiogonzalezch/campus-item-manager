"""Borrower routes. No rules here: the service decides, the router translates (CL-3)."""

from fastapi import APIRouter, status

from app.api.dependencies import BorrowerServiceDep
from app.modules.borrowers.schemas import BorrowerCreate, BorrowerResponse, BorrowerUpdate

router = APIRouter(prefix="/borrowers", tags=["Borrowers"])


@router.get("", response_model=list[BorrowerResponse], summary="Listar prestatarios")
def list_borrowers(service: BorrowerServiceDep) -> list[BorrowerResponse]:
    return [BorrowerResponse.from_domain(b, p) for b, p in service.list()]


@router.get("/{borrower_id}", response_model=BorrowerResponse, summary="Consultar un prestatario")
def get_borrower(borrower_id: int, service: BorrowerServiceDep) -> BorrowerResponse:
    return BorrowerResponse.from_domain(*service.get(borrower_id))


@router.post(
    "",
    response_model=BorrowerResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Registrar un prestatario con su persona",
)
def create_borrower(data: BorrowerCreate, service: BorrowerServiceDep) -> BorrowerResponse:
    return BorrowerResponse.from_domain(*service.create(data))


@router.patch(
    "/{borrower_id}",
    response_model=BorrowerResponse,
    summary="Actualizar o desactivar un prestatario",
)
def update_borrower(
    borrower_id: int, data: BorrowerUpdate, service: BorrowerServiceDep
) -> BorrowerResponse:
    return BorrowerResponse.from_domain(*service.update(borrower_id, data))
