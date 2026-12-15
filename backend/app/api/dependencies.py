"""Dependency wiring: the only place where implementations are chosen (PT §4.2).

Routes ask for a service with an Annotated alias (e.g. CatalogServiceDep); tests replace a
provider with app.dependency_overrides. F4 swaps the memory repositories for SQL ones that
receive a database session; F5 reads the operator from the session.
"""

from typing import Annotated

from fastapi import Depends

from app.modules.borrowers.repository import BorrowerRepository
from app.modules.borrowers.repository_memory import BorrowerMemoryRepository
from app.modules.borrowers.service import BorrowerService
from app.modules.catalogs.repository import CatalogRepository
from app.modules.catalogs.repository_memory import CatalogMemoryRepository
from app.modules.catalogs.service import CatalogService
from app.modules.people.repository import PersonRepository
from app.modules.people.repository_memory import PersonMemoryRepository
from app.modules.people.service import PersonService

# One instance per memory repository, created at import time: the data must survive
# between requests (a new instance per request would start empty every time).
_catalog_repository = CatalogMemoryRepository()
_person_repository = PersonMemoryRepository()
_borrower_repository = BorrowerMemoryRepository()


# ----------------------------------------------------------------------------- repositories
def get_catalog_repository() -> CatalogRepository:
    return _catalog_repository


def get_person_repository() -> PersonRepository:
    return _person_repository


def get_borrower_repository() -> BorrowerRepository:
    return _borrower_repository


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


CatalogServiceDep = Annotated[CatalogService, Depends(get_catalog_service)]
BorrowerServiceDep = Annotated[BorrowerService, Depends(get_borrower_service)]
