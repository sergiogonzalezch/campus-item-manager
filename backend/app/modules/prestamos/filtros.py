# ================================================================================================
# ARCHIVO: app/modules/prestamos/filtros.py
# CAPA: Filtros   ·   FASE: 2
# ------------------------------------------------------------------------------------------------
# FUNCIÓN
#   Parámetros de búsqueda de préstamos.
#
# QUÉ VA AQUÍ
#   - PrestamoFiltros: estado, prestatario_id, ubicacion_id, desde y hasta (inicio incluido, fin
#     excluido), solo_pendientes, solo_vencidos.
#
# CÓMO CONSTRUIRLO (en este orden)
#   1. Define la clase con opcionales y valida que desde sea menor que hasta.
#   2. Úsala con Depends() en el router.
#
# NO VA AQUÍ
#   - Paginación.
#   - Acceso a datos.
#
# REFERENCIAS
#   Workbook S6 L6 · PT §12 (intervalos) y §14
# ================================================================================================
