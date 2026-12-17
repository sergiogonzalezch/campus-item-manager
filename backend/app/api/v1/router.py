"""Router aggregator: main.py includes only this one.

Each module defines its own prefix and tags. Order: catalogs, borrowers, items, loans.
A new module adds one line here and nothing else in the API layer.
"""

from fastapi import APIRouter

from app.api.v1.routes.borrowers import router as borrowers_router
from app.api.v1.routes.catalogs import router as catalogs_router
from app.api.v1.routes.items import router as items_router
from app.api.v1.routes.loans import router as loans_router

api_router = APIRouter()
api_router.include_router(catalogs_router)
api_router.include_router(borrowers_router)
api_router.include_router(items_router)
api_router.include_router(loans_router)
