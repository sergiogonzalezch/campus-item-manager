"""Router aggregator: main.py includes only this one.

Each module defines its own prefix and tags. Order: catalogs, borrowers, items, loans.
A new module adds one line here and nothing else in the API layer.
"""

from fastapi import APIRouter

from app.modules.catalogs.router import router as catalogs_router

api_router = APIRouter()
api_router.include_router(catalogs_router)
