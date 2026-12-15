# ================================================================================================
# ARCHIVO: app/core/tiempo.py
# CAPA: Núcleo · Utilidades   ·   FASE: 1
# ------------------------------------------------------------------------------------------------
# FUNCIÓN
#   Un único lugar para obtener la hora actual en UTC.
#
# QUÉ VA AQUÍ
#   - ahora_utc(): devuelve la fecha y hora actual con zona UTC.
#   - Más adelante, funciones para convertir el día institucional a UTC con intervalo de fin
#     excluido (F8).
#
# CÓMO CONSTRUIRLO (en este orden)
#   1. Escribe ahora_utc() con la zona UTC explícita.
#   2. Úsala en lugar de llamar a la hora del sistema en cada service.
#
# NO VA AQUÍ
#   - Reglas de negocio.
#
# REFERENCIAS
#   Workbook S6 L3 (función _now) · PT §7.1 (fechas en UTC)
# ================================================================================================
