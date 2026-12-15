# ================================================================================================
# ARCHIVO: app/api/v1/router.py
# CAPA: API · Agregador de routers   ·   FASE: 1
# ------------------------------------------------------------------------------------------------
# FUNCIÓN
#   Reunir los routers de todos los módulos en uno solo, para que main.py incluya una sola cosa.
#
# QUÉ VA AQUÍ
#   - Un APIRouter raíz sin lógica.
#   - include_router de cada módulo en el orden: catalogos, prestatarios, articulos, prestamos.
#   - Cada módulo define su propio prefix y tags; aquí no se repiten.
#
# CÓMO CONSTRUIRLO (en este orden)
#   1. Crea el router raíz.
#   2. Incluye los routers de los módulos que ya existen.
#   3. Cada fase nueva agrega una línea aquí y ninguna otra cosa en la capa API.
#
# NO VA AQUÍ
#   - Rutas con lógica.
#   - Prefijos de los módulos (viven en cada router).
#
# REFERENCIAS
#   Workbook S5 L7 (APIRouter) y S10 L2 (estructura modular) · PT §15
# ================================================================================================
