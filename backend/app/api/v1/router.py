"""Agregador de routers: main.py incluye solo este.

Cada módulo define su propio prefix y tags. Orden: catalogos, prestatarios, articulos,
prestamos. Un módulo nuevo agrega una línea aquí y nada más en la capa API.
"""

from fastapi import APIRouter

api_router = APIRouter()

# Los routers de los módulos se incluyen aquí conforme existan, por ejemplo:
# api_router.include_router(catalogos_router)
