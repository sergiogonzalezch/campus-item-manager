# ================================================================================================
# ARCHIVO: app/middleware/contexto_peticion.py
# CAPA: Middleware   ·   FASE: 2  (cambia en: F11 (logs estructurados))
# ------------------------------------------------------------------------------------------------
# FUNCIÓN
#   Dar contexto a cada petición: ID de correlación, tiempo de proceso y una línea de log.
#
# QUÉ VA AQUÍ
#   - Si la petición trae X-Request-ID, se respeta; si no, se genera uno nuevo.
#   - El ID se guarda en el estado de la petición para que los handlers de error lo lean.
#   - La respuesta devuelve X-Request-ID y X-Process-Time.
#   - Una línea de log por petición: método, ruta, estado y duración. Nivel según el estado.
#   - En main.py, CORS expone esos dos headers (expose_headers).
#
# CÓMO CONSTRUIRLO (en este orden)
#   1. Escribe el middleware como función con el decorador de FastAPI o como clase, igual que en
#      la Semana 5.
#   2. Mide el tiempo antes y después de llamar al siguiente eslabón.
#   3. Nunca registres cuerpos de petición, cookies ni contraseñas.
#
# NO VA AQUÍ
#   - Autenticación ni autorización.
#   - Reglas de negocio.
#
# REFERENCIAS
#   Workbook S5 L6 y S6 L7 · PT §14 (ID de correlación)
# ================================================================================================
