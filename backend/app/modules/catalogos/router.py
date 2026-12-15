# ================================================================================================
# ARCHIVO: app/modules/catalogos/router.py
# CAPA: Router   ·   FASE: 1
# ------------------------------------------------------------------------------------------------
# FUNCIÓN
#   Exponer los catálogos por HTTP.
#
# QUÉ VA AQUÍ
#   - router = APIRouter(prefix='/catalogos', tags=['Catálogos']).
#   - GET /catalogos/{tipo} → 200 con la lista. {tipo} es el Enum de schemas.py (un valor inválido
#     da 422).
#   - F2: POST /catalogos/{tipo} → 201, PATCH /catalogos/{tipo}/{id} → 200.
#   - Cada ruta recibe el service con Depends() y no contiene reglas.
#
# CÓMO CONSTRUIRLO (en este orden)
#   1. Define el router.
#   2. Escribe la ruta GET.
#   3. Delega al service y devuelve con response_model.
#
# NO VA AQUÍ
#   - Reglas de negocio.
#   - Acceso directo al repositorio.
#
# REFERENCIAS
#   Workbook S6 L3 (Paso 5: router)
# ================================================================================================
