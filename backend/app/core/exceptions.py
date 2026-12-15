# ================================================================================================
# ARCHIVO: app/core/exceptions.py
# CAPA: Núcleo · Errores de dominio   ·   FASE: 1  (cambia en: F2 (código de error y subclases))
# ------------------------------------------------------------------------------------------------
# FUNCIÓN
#   Definir los errores del negocio, sin una sola referencia a HTTP. Los services los lanzan; el
#   handler los traduce.
#
# QUÉ VA AQUÍ
#   - ErrorDeDominio: clase base con 'mensaje' y, desde F2, 'codigo_error' y 'estado_http'
#     sugerido como atributo de clase.
#   - NoEncontradoError(recurso, identificador): el recurso no existe. Se traduce a 404.
#   - ConflictoError(mensaje): el estado actual impide la operación (artículo no disponible,
#     detalle ya devuelto). Se traduce a 409.
#   - ReglaDeNegocioError(mensaje): una regla del HOR se incumple y no encaja en las anteriores.
#     Se traduce a 422 o 409 según se decida.
#   - F2: DuplicadoError (valor único repetido) y EnUsoError (catálogo o registro referenciado),
#     ambos hijos de ConflictoError.
#   - Cada excepción lleva datos útiles (recurso, id, lista de artículos afectados) para que el
#     handler arme una respuesta clara.
#
# CÓMO CONSTRUIRLO (en este orden)
#   1. F1: escribe la base y NoEncontradoError. Agrega ConflictoError cuando el servicio de
#      préstamos lo pida (lección 4).
#   2. F2: agrega el código de error estable a cada clase y las dos clases de unicidad y uso.
#   3. Verifica la jerarquía desde una consola de Python, sin servidor.
#
# NO VA AQUÍ
#   - Importar FastAPI, Starlette o HTTPException.
#   - Textos pensados para pantalla de HTML.
#
# REFERENCIAS
#   Workbook S6 L2 (Paso 4) y L6 · PT §14 (códigos 404, 409, 422)
# ================================================================================================
