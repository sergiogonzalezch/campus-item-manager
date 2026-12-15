# ================================================================================================
# ARCHIVO: app/modules/prestamos/schemas.py
# CAPA: Esquema   ·   FASE: 1
# ------------------------------------------------------------------------------------------------
# FUNCIÓN
#   Contratos de entrega y devolución (PT §14.1 y §14.2).
#
# QUÉ VA AQUÍ
#   - PrestamoBase: prestatario_id, ubicacion_id, fecha_limite opcional.
#   - PrestamoCrear(Base): agrega articulos (lista de DetalleEntregaCrear: articulo_id y
#     condicion_entrega). Al menos uno y sin repetidos (RN-03).
#   - No existe PrestamoActualizar: no hay PATCH de préstamos.
#   - DevolucionCrear: detalles (lista de DetalleDevolucionCrear: detalle_id,
#     condicion_devolucion, observacion_devolucion opcional hasta 500).
#   - PrestamoInDB(Base): agrega id, folio, estado, fecha_prestamo y fecha_cierre.
#   - PrestamoRespuesta(InDB): agrega detalles (DetallePrestamoRespuesta) y calculados pendientes
#     y vencido. Ver diagrama CL-8.
#   - F2: PrestamoPagina.
#   - No existe campo de observaciones de entrega (PT §14.1). El servidor decide folio, fecha
#     efectiva y operador.
#
# CÓMO CONSTRUIRLO (en este orden)
#   1. Define los esquemas de entrada con validadores.
#   2. Define la respuesta con campos calculados.
#   3. Una condición dañada no se acepta en una entrega ordinaria.
#
# NO VA AQUÍ
#   - Reglas que consultan datos (existencia, disponibilidad).
#
# REFERENCIAS
#   Workbook S5 L2, L3 y L4, S6 L5 · PT §14.1, §14.2 · RN-03
# ================================================================================================
