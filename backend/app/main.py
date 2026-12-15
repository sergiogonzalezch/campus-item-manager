# ================================================================================================
# ARCHIVO: app/main.py
# CAPA: Aplicación   ·   FASE: 1  (cambia en: F2 (middleware y handlers), F4/F6 (lifespan))
# ------------------------------------------------------------------------------------------------
# FUNCIÓN
#   Armar la aplicación FastAPI y nada más. Es el único archivo que conoce a todos los demás.
#
# QUÉ VA AQUÍ
#   - Crear la instancia de FastAPI con título, versión y descripción tomados de settings.
#   - Registrar CORS con los orígenes de settings (explícitos, sin '*' con credenciales).
#   - Registrar los exception handlers llamando a la función de core/error_handlers.py (F2).
#   - Registrar el middleware de contexto de petición (F2).
#   - Incluir el router agregado de api/v1/router.py bajo settings.api_prefix.
#   - El health check GET / (no pertenece a ningún recurso).
#
# CÓMO CONSTRUIRLO (en este orden)
#   1. F1: crea la app, CORS, el handler de errores de dominio y el health check. Verifica con
#      uvicorn y /docs.
#   2. F2: agrega el middleware y la documentación general (tags, descripción).
#   3. F4 en adelante: agrega el lifespan para verificar la base al arrancar.
#
# NO VA AQUÍ
#   - Reglas de negocio ni consultas.
#   - Rutas de recursos (van en cada router).
#   - Valores de configuración escritos a mano (van en settings).
#
# REFERENCIAS
#   Workbook S6 L2 (Paso 5: main.py) · PT §4.1
# ================================================================================================
