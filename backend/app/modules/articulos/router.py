# ================================================================================================
# ARCHIVO: app/modules/articulos/router.py
# CAPA: Router   ·   FASE: 1
# ------------------------------------------------------------------------------------------------
# FUNCIÓN
#   Rutas del inventario.
#
# QUÉ VA AQUÍ
#   - router = APIRouter(prefix='/articulos', tags=['Artículos']).
#   - GET '' → 200 (F2: filtros y página). GET '/{id}' → 200 o 404.
#   - POST '' → 201, 404 (tipo o anaquel inexistente), 409 (etiqueta o código repetido) o 422.
#   - PATCH '/{id}' → 200, 404, 409 o 422.
#   - F6: POST '/{id}/bajas', POST '/{id}/reactivaciones', POST '/{id}/imagen'.
#
# CÓMO CONSTRUIRLO (en este orden)
#   1. Define el router.
#   2. Escribe las rutas de lectura, luego POST, luego PATCH.
#   3. Cada ruta es delgada: recibe, llama al service, devuelve.
#
# NO VA AQUÍ
#   - Reglas de negocio.
#
# REFERENCIAS
#   Workbook S6 L3 · PT §14
# ================================================================================================
