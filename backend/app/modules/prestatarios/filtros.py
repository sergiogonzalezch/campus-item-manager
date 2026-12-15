# ================================================================================================
# ARCHIVO: app/modules/prestatarios/filtros.py
# CAPA: Filtros   ·   FASE: 2
# ------------------------------------------------------------------------------------------------
# FUNCIÓN
#   Parámetros de búsqueda del listado, inyectables con Depends().
#
# QUÉ VA AQUÍ
#   - PrestatarioFiltros: texto (nombre o matrícula, mínimo 2 caracteres), tipo, activo.
#   - Se construye desde los query params y se entrega al repositorio.
#
# CÓMO CONSTRUIRLO (en este orden)
#   1. Define la clase con valores opcionales.
#   2. Úsala con Depends() en el router y pásala al service.
#
# NO VA AQUÍ
#   - Paginación (va en core/paginacion.py).
#   - Acceso a datos.
#
# REFERENCIAS
#   Workbook S6 L6 (TaskFilterParams) · PT §14
# ================================================================================================
