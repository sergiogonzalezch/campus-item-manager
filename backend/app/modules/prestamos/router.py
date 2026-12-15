# ================================================================================================
# ARCHIVO: app/modules/prestamos/router.py
# CAPA: Router   ·   FASE: 1
# ------------------------------------------------------------------------------------------------
# FUNCIÓN
#   Rutas de préstamos.
#
# QUÉ VA AQUÍ
#   - router = APIRouter(prefix='/prestamos', tags=['Préstamos']).
#   - GET '' → 200 (F2: filtros y página). GET '/{id}' → 200 o 404.
#   - POST '' → 201 con el préstamo; 404 si algo referenciado no existe; 409 si un artículo no
#     está disponible; 422 si el cuerpo es inválido.
#   - POST '/{id}/devoluciones' → 200 con el préstamo actualizado; 404, 409 (ya devuelto) o 422.
#   - El operador se obtiene con Depends(get_operador_actual) y se pasa al service.
#   - F9: GET '/{id}/comprobante'.
#
# CÓMO CONSTRUIRLO (en este orden)
#   1. Define el router.
#   2. Escribe las rutas de lectura, luego POST, luego devoluciones.
#   3. Documenta los errores posibles de cada ruta con responses= en F2.
#
# NO VA AQUÍ
#   - Reglas de negocio.
#   - Calcular estados o fechas.
#
# REFERENCIAS
#   Workbook S6 L3 y L4 · PT §14, §14.1, §14.2
# ================================================================================================
