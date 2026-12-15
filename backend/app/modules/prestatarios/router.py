# ================================================================================================
# ARCHIVO: app/modules/prestatarios/router.py
# CAPA: Router   ·   FASE: 1
# ------------------------------------------------------------------------------------------------
# FUNCIÓN
#   Rutas de prestatarios.
#
# QUÉ VA AQUÍ
#   - router = APIRouter(prefix='/prestatarios', tags=['Prestatarios']).
#   - GET '' → 200 lista (F2: con filtros y página). GET '/{id}' → 200 o 404.
#   - POST '' → 201 o 409 (matrícula repetida) o 422. PATCH '/{id}' → 200, 404 o 422.
#   - Todas con response_model y el service por Depends().
#
# CÓMO CONSTRUIRLO (en este orden)
#   1. Define el router.
#   2. Escribe las rutas de lectura, luego POST, luego PATCH.
#   3. Documenta respuestas posibles con responses= en F2.
#
# NO VA AQUÍ
#   - Reglas de negocio.
#   - Acceso a repositorios.
#
# REFERENCIAS
#   Workbook S6 L3 (Paso 5)
# ================================================================================================
