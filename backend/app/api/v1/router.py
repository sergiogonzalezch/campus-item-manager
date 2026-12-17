"""Router aggregator: main.py includes only this one.

Each router (app/routers/<entity>.py) defines its own prefix and tags.
Order: catalogs, borrowers, items, loans.
A new router adds one line here and nothing else in the API layer.
"""

from fastapi import APIRouter

from app.routers.borrowers import router as borrowers_router
from app.routers.catalogs import router as catalogs_router
from app.routers.items import router as items_router
from app.routers.loans import router as loans_router

api_router = APIRouter()
api_router.include_router(catalogs_router)
api_router.include_router(borrowers_router)
api_router.include_router(items_router)
api_router.include_router(loans_router)
