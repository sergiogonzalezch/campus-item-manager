# ================================================================================================
# ARCHIVO: app/core/error_handlers.py
# CAPA: Núcleo · Traducción a HTTP   ·   FASE: 2  (cambia en: F5 (401 y 403) y F11 (429))
# ------------------------------------------------------------------------------------------------
# FUNCIÓN
#   Convertir los errores de dominio en respuestas HTTP en un solo lugar. Los routers y services
#   no hacen este trabajo.
#
# QUÉ VA AQUÍ
#   - Una función registrar_handlers(app) que main.py llama una vez.
#   - Un handler para ErrorDeDominio que usa el estado y el código de la excepción. Un solo
#     handler atrapa todas las hijas.
#   - Formato único de respuesta: detail, error_code, status_code y correlation_id (PT §14).
#   - Los 422 de validación de FastAPI conservan su formato estándar; solo se les puede agregar el
#     correlation_id.
#
# CÓMO CONSTRUIRLO (en este orden)
#   1. Lee el ID de correlación del estado de la petición (lo deja el middleware).
#   2. Arma la respuesta JSON con el estado de la excepción.
#   3. Registra el handler en la app dentro de registrar_handlers.
#
# NO VA AQUÍ
#   - Lógica de negocio.
#   - Un handler por tipo de excepción (la jerarquía existe para evitarlo).
#
# REFERENCIAS
#   Workbook S6 L6 · PT §14
# ================================================================================================
