# ================================================================================================
# ARCHIVO: app/core/paginacion.py
# CAPA: Núcleo · Paginación compartida   ·   FASE: 2
# ------------------------------------------------------------------------------------------------
# FUNCIÓN
#   Definir una sola vez cómo se pagina cualquier listado (DRY).
#
# QUÉ VA AQUÍ
#   - PaginacionParams: skip (0 o más) y limit (1 a 100, por defecto 20), inyectable con
#     Depends().
#   - Pagina[T]: contenedor genérico con items, total, skip y limit para las respuestas de
#     listado.
#   - Una función auxiliar para recortar una lista en memoria (la usan los repositorios de
#     memoria).
#
# CÓMO CONSTRUIRLO (en este orden)
#   1. Define los parámetros con validación declarativa (Query con ge y le).
#   2. Define el modelo genérico de la página.
#   3. Úsalo desde los routers y repositorios de todos los módulos; no repitas skip y limit en
#      otro lugar.
#
# NO VA AQUÍ
#   - Conocer entidades concretas (artículos, préstamos).
#   - Consultas a la base.
#
# REFERENCIAS
#   Workbook S6 L6 (PaginationParams) · PT §14 (filtros y paginación)
# ================================================================================================
