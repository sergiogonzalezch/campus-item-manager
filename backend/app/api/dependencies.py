"""Dependency wiring: the only place where implementations are chosen (PT §4.2).

Routes ask for a service with an Annotated alias (e.g. CatalogServiceDep); tests replace a
provider with app.dependency_overrides. F4 swaps the memory repositories for SQL ones that
receive a database session; F5 reads the operator from the session.

Cross-module contract: ItemService needs to know which items are on loan, but items must not
import loans. It asks for a PendingCheckoutReader, and the loan repository is handed in here.
"""

from typing import Annotated

from fastapi import Depends, Query

from app.core.config import settings
from app.filters.borrower_filters import BorrowerQuery
from app.filters.catalog_filters import CatalogQuery
from app.filters.item_filters import ItemQuery
from app.filters.loan_filters import LoanQuery
from app.infrastructure.memory.borrowers import BorrowerMemoryRepository
from app.infrastructure.memory.catalogs import CatalogMemoryRepository
from app.infrastructure.memory.items import ItemMemoryRepository
from app.infrastructure.memory.loans import LoanMemoryRepository
from app.infrastructure.memory.people import PersonMemoryRepository
from app.infrastructure.seed.catalogs import CATALOG_SEED
from app.repositories.borrower_repository import BorrowerRepository
from app.repositories.catalog_repository import CatalogRepository
from app.repositories.item_repository import ItemRepository, PendingCheckoutReader
from app.repositories.loan_repository import LoanRepository
from app.repositories.person_repository import PersonRepository
from app.services.borrower_service import BorrowerService
from app.services.catalog_service import CatalogService
from app.services.item_service import ItemService
from app.services.loan_service import LoanService
from app.services.person_service import PersonService

# One instance per memory repository, created at import time: the data must survive
# between requests (a new instance per request would start empty every time).
_catalog_repository = CatalogMemoryRepository(seed=CATALOG_SEED)
_person_repository = PersonMemoryRepository()
_borrower_repository = BorrowerMemoryRepository()
_item_repository = ItemMemoryRepository()
_loan_repository = LoanMemoryRepository()


# ----------------------------------------------------------------------------- repositories
def get_catalog_repository() -> CatalogRepository:
    return _catalog_repository


def get_person_repository() -> PersonRepository:
    return _person_repository


def get_borrower_repository() -> BorrowerRepository:
    return _borrower_repository


def get_item_repository() -> ItemRepository:
    return _item_repository


def get_loan_repository() -> LoanRepository:
    return _loan_repository


def get_pending_checkout_reader() -> PendingCheckoutReader:
    # The loan repository answers this question; items only sees the narrow contract.
    return _loan_repository


# ----------------------------------------------------------------------------- services
def get_catalog_service(
    repository: Annotated[CatalogRepository, Depends(get_catalog_repository)],
) -> CatalogService:
    return CatalogService(repository)


def get_person_service(
    repository: Annotated[PersonRepository, Depends(get_person_repository)],
) -> PersonService:
    return PersonService(repository)


def get_borrower_service(
    repository: Annotated[BorrowerRepository, Depends(get_borrower_repository)],
    person_service: Annotated[PersonService, Depends(get_person_service)],
    catalog_service: Annotated[CatalogService, Depends(get_catalog_service)],
) -> BorrowerService:
    return BorrowerService(repository, person_service, catalog_service)


def get_item_service(
    repository: Annotated[ItemRepository, Depends(get_item_repository)],
    pending_checkouts: Annotated[PendingCheckoutReader, Depends(get_pending_checkout_reader)],
    catalog_service: Annotated[CatalogService, Depends(get_catalog_service)],
) -> ItemService:
    return ItemService(repository, pending_checkouts, catalog_service)


def get_loan_service(
    repository: Annotated[LoanRepository, Depends(get_loan_repository)],
    borrower_service: Annotated[BorrowerService, Depends(get_borrower_service)],
    item_service: Annotated[ItemService, Depends(get_item_service)],
    catalog_service: Annotated[CatalogService, Depends(get_catalog_service)],
) -> LoanService:
    return LoanService(repository, borrower_service, item_service, catalog_service)


# ----------------------------------------------------------------------------- operator
def get_current_operator() -> int:
    """F1: the fixed demo operator from settings. F5: the user of the session (RN-18)."""
    return settings.demo_operator_id


CatalogServiceDep = Annotated[CatalogService, Depends(get_catalog_service)]
BorrowerServiceDep = Annotated[BorrowerService, Depends(get_borrower_service)]
ItemServiceDep = Annotated[ItemService, Depends(get_item_service)]
LoanServiceDep = Annotated[LoanService, Depends(get_loan_service)]
CurrentOperatorDep = Annotated[int, Depends(get_current_operator)]

# Query string of each listing: filters and pagination in ONE Pydantic model (D-17). Query()
# makes FastAPI read the model's fields from the query string; extra="forbid" turns an
# unknown parameter into a 422. The filter files know nothing about FastAPI: Query() is here.
CatalogQueryDep = Annotated[CatalogQuery, Query()]
BorrowerQueryDep = Annotated[BorrowerQuery, Query()]
ItemQueryDep = Annotated[ItemQuery, Query()]
LoanQueryDep = Annotated[LoanQuery, Query()]
