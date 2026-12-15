"""Dependency wiring: the only place where implementations are chosen (PT §4.2).

Routes ask for a service with an Annotated alias (e.g. CatalogServiceDep); tests replace a
provider with app.dependency_overrides. F4 swaps the memory repositories for SQL ones that
receive a database session; F5 reads the operator from the session.
"""

from typing import Annotated

from fastapi import Depends

from app.modules.catalogs.repository import CatalogRepository
from app.modules.catalogs.repository_memory import CatalogMemoryRepository
from app.modules.catalogs.service import CatalogService

# One instance per memory repository, created at import time: the data must survive
# between requests (a new instance per request would start from the seed every time).
_catalog_repository = CatalogMemoryRepository()


def get_catalog_repository() -> CatalogRepository:
    return _catalog_repository


def get_catalog_service(
    repository: Annotated[CatalogRepository, Depends(get_catalog_repository)],
) -> CatalogService:
    return CatalogService(repository)


CatalogServiceDep = Annotated[CatalogService, Depends(get_catalog_service)]
