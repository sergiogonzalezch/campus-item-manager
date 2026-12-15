# ================================================================================================
# ARCHIVO: app/modules/prestamos/repository_memoria.py
# CAPA: Repositorio · Memoria   ·   FASE: 1
# ------------------------------------------------------------------------------------------------
# FUNCIÓN
#   Implementación en memoria de préstamos.
#
# QUÉ VA AQUÍ
#   - Diccionario id → Prestamo, contador de ID y de servicios.
#   - tiene_entrega_pendiente recorre los detalles sin fecha de devolución.
#   - guardar reemplaza el objeto completo de una sola vez (nada de estados intermedios).
#
# CÓMO CONSTRUIRLO (en este orden)
#   1. Implementa el contrato.
#   2. Devuelve None cuando algo no existe.
#
# NO VA AQUÍ
#   - Errores de dominio.
#
# REFERENCIAS
#   Workbook S6 L3
# ================================================================================================
