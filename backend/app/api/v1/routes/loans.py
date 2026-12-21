"""Loan routes. No rules and no computed statuses here: the service and the domain decide."""

from fastapi import APIRouter, status

from app.api.dependencies import CurrentOperatorDep, LoanQueryDep, LoanServiceDep
from app.api.v1.responses import errors
from app.schemas.loan_schemas import LoanCreate, LoanPage, LoanResponse, ReturnCreate

router = APIRouter(prefix="/loans", tags=["Loans"])


@router.get(
    "",
    response_model=LoanPage,
    summary="Buscar préstamos",
    description="Del más nuevo al más viejo. El periodo filtra la fecha de entrega: incluye "
    "date_from y excluye date_to; ambas con zona horaria.",
    responses=errors(),
)
def list_loans(query: LoanQueryDep, service: LoanServiceDep) -> LoanPage:
    return LoanPage.from_domain(service.list(query))


@router.get(
    "/{loan_id}",
    response_model=LoanResponse,
    summary="Consultar un préstamo",
    responses=errors(404),
)
def get_loan(loan_id: int, service: LoanServiceDep) -> LoanResponse:
    return LoanResponse.from_domain(service.get(loan_id))


@router.post(
    "",
    response_model=LoanResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Entregar artículos (crear préstamo)",
    description="Todo o nada: si un artículo no está disponible no se entrega ninguno (409, con "
    "la lista en details).",
    responses=errors(404, 409, business_rule=True),
)
def create_loan(
    data: LoanCreate, service: LoanServiceDep, operator_id: CurrentOperatorDep
) -> LoanResponse:
    return LoanResponse.from_domain(service.create(data, operator_id))


@router.post(
    "/{loan_id}/returns",
    response_model=LoanResponse,
    summary="Registrar una devolución total o parcial",
    description="El estado del préstamo se recalcula: parcial mientras quede algo, cerrado al "
    "volver todo.",
    responses=errors(404, 409, business_rule=True),
)
def return_items(
    loan_id: int, data: ReturnCreate, service: LoanServiceDep, operator_id: CurrentOperatorDep
) -> LoanResponse:
    return LoanResponse.from_domain(service.return_items(loan_id, data, operator_id))
