# ================================================================================================
# ARCHIVO: app/modules/articulos/filtros.py
# CAPA: Filtros   ·   FASE: 2
# ------------------------------------------------------------------------------------------------
# FUNCIÓN
#   Parámetros de búsqueda del inventario.
#
# QUÉ VA AQUÍ
#   - ArticuloFiltros: texto (nombre, etiqueta o código), tipo_id, estado_operativo, condicion,
#     solo_disponibles.
#
# CÓMO CONSTRUIRLO (en este orden)
#   1. Define la clase con opcionales.
#   2. Usa Depends() en el router y pásala al service.
#
# NO VA AQUÍ
#   - Paginación.
#   - Acceso a datos.
#
# REFERENCIAS
#   Workbook S6 L6 · PT §9.4 (selector de equipos)
# ================================================================================================
