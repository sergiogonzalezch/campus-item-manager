"""Router aggregator: main.py includes only this one.

Each module defines its own prefix and tags. Order: catalogs, borrowers, items, loans.
A new module adds one line here and nothing else in the API layer.
"""

from fastapi import APIRouter

from app.modules.borrowers.router import router as borrowers_router
from app.modules.catalogs.router import router as catalogs_router
from app.modules.items.router import router as items_router
from app.modules.loans.router import router as loans_router

api_router = APIRouter()
api_router.include_router(catalogs_router)
api_router.include_router(borrowers_router)
api_router.include_router(items_router)
api_router.include_router(loans_router)
