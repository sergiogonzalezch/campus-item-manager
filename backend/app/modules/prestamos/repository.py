# ================================================================================================
# ARCHIVO: app/modules/prestamos/repository.py
# CAPA: Repositorio · Contrato   ·   FASE: 1
# ------------------------------------------------------------------------------------------------
# FUNCIÓN
#   Contrato de acceso a préstamos y servicios.
#
# QUÉ VA AQUÍ
#   - Protocol con: obtener_con_detalles(id), listar(filtros, paginacion) → (items, total),
#     guardar(prestamo), siguiente_folio(), registrar_servicio(servicio).
#   - tiene_entrega_pendiente(articulo_id) y articulos_con_entrega_pendiente(ids).
#   - F4: se agrega la unidad de trabajo; F6: guardar participa de una transacción.
#
# CÓMO CONSTRUIRLO (en este orden)
#   1. Escribe solo las firmas.
#
# NO VA AQUÍ
#   - Implementaciones.
#
# REFERENCIAS
#   PT §8 (PrestamoRepository) · Workbook S8 L7
# ================================================================================================
