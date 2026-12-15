# ================================================================================================
# ARCHIVO: app/modules/prestamos/models.py
# CAPA: Modelo   ·   FASE: 1  (cambia en: F4 (clase base SQLAlchemy))
# ------------------------------------------------------------------------------------------------
# FUNCIÓN
#   El préstamo y sus partes. Aquí vive el comportamiento propio del dominio.
#
# QUÉ VA AQUÍ
#   - Prestamo: id, folio, prestatario_id, ubicacion_id, estado, fecha_prestamo, fecha_limite
#     (opcional), fecha_cierre (opcional), detalles (lista).
#   - DetallePrestamo: id, articulo_id, fecha_entrega, condicion_entrega, fecha_devolucion,
#     condicion_devolucion, observacion_devolucion, servicio_devolucion_id.
#   - Servicio: id, prestamo_id, usuario_id, tipo (TipoServicio), fecha.
#   - Métodos del dominio (PT §8): Prestamo.tiene_pendientes(), Prestamo.cerrar() o recalcular
#     estado, DetallePrestamo.esta_pendiente(), DetallePrestamo.registrar_devolucion(...).
#
# CÓMO CONSTRUIRLO (en este orden)
#   1. Define los tres dataclasses.
#   2. Escribe los métodos de dominio sin acceso a datos.
#   3. registrar_devolucion no puede ejecutarse dos veces (RN-07) ni producir fecha anterior a la
#      entrega (RN-16).
#
# NO VA AQUÍ
#   - Disponibilidad de artículos (consulta a otro módulo).
#   - Imports de FastAPI.
#
# REFERENCIAS
#   PT §6, §7, §8, §9.1 · RN-07, RN-09, RN-16
# ================================================================================================
