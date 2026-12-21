"""Loan routes. No rules and no computed statuses here: the service and the domain decide."""

from fastapi import APIRouter, status

from app.api.dependencies import CurrentOperatorDep, LoanQueryDep, LoanServiceDep
from app.schemas.loan_schemas import LoanCreate, LoanPage, LoanResponse, ReturnCreate

router = APIRouter(prefix="/loans", tags=["Loans"])


@router.get("", response_model=LoanPage, summary="Buscar préstamos")
def list_loans(query: LoanQueryDep, service: LoanServiceDep) -> LoanPage:
    return LoanPage.from_domain(service.list(query))


@router.get("/{loan_id}", response_model=LoanResponse, summary="Consultar un préstamo")
def get_loan(loan_id: int, service: LoanServiceDep) -> LoanResponse:
    return LoanResponse.from_domain(service.get(loan_id))


@router.post(
    "",
    response_model=LoanResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Entregar artículos (crear préstamo)",
)
def create_loan(
    data: LoanCreate, service: LoanServiceDep, operator_id: CurrentOperatorDep
) -> LoanResponse:
    return LoanResponse.from_domain(service.create(data, operator_id))


@router.post(
    "/{loan_id}/returns",
    response_model=LoanResponse,
    summary="Registrar una devolución total o parcial",
)
def return_items(
    loan_id: int, data: ReturnCreate, service: LoanServiceDep, operator_id: CurrentOperatorDep
) -> LoanResponse:
    return LoanResponse.from_domain(service.return_items(loan_id, data, operator_id))
