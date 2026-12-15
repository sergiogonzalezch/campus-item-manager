# ================================================================================================
# ARCHIVO: app/modules/articulos/service.py
# CAPA: Servicio   ·   FASE: 1
# ------------------------------------------------------------------------------------------------
# FUNCIÓN
#   Reglas del inventario.
#
# QUÉ VA AQUÍ
#   - crear(datos): valida que tipo y anaquel existan (NoEncontradoError); etiqueta y código de
#     barras únicos (DuplicadoError, RN-26); condición dañada → estado en_revision (RN-28).
#   - obtener(id), listar(filtros, paginacion).
#   - actualizar(id, datos): solo lo enviado. Si el artículo está prestado no se aceptan cambios
#     de condición ni de estado (RN-27, ConflictoError).
#   - Un método de consulta de disponibilidad que usa el service de préstamos a través de su
#     contrato (sin importar su router).
#   - F6: dar_de_baja y reactivar con motivo e historial.
#
# CÓMO CONSTRUIRLO (en este orden)
#   1. Escribe obtener y listar.
#   2. Escribe crear con sus validaciones, una por una.
#   3. Escribe actualizar con la regla RN-27.
#
# NO VA AQUÍ
#   - Importar FastAPI.
#   - Guardar datos (lo hace el repositorio).
#
# REFERENCIAS
#   RN-05, RN-26, RN-27, RN-28 · Workbook S6 L3, L4 y L5
# ================================================================================================
