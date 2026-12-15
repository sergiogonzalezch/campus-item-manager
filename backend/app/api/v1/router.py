"""Router aggregator: main.py includes only this one.

Each module defines its own prefix and tags. Order: catalogs, borrowers, items, loans.
A new module adds one line here and nothing else in the API layer.
"""

from fastapi import APIRouter

api_router = APIRouter()

# Module routers are included here as they come to exist, for example:
# api_router.include_router(catalogs_router)
