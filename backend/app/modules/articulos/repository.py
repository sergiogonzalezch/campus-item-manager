# ================================================================================================
# ARCHIVO: app/modules/articulos/repository.py
# CAPA: Repositorio · Contrato   ·   FASE: 1
# ------------------------------------------------------------------------------------------------
# FUNCIÓN
#   Contrato de acceso a artículos.
#
# QUÉ VA AQUÍ
#   - Protocol con: obtener(id), obtener_varios(ids), buscar_por_etiqueta,
#     buscar_por_codigo_barras, listar(filtros, paginacion) → (items, total), agregar, actualizar.
#   - F4: bloquear_por_ids(ids) para la entrega transaccional (se usa desde F6).
#   - tiene_entrega_pendiente(id): lo responde el repositorio de préstamos; se declara aquí solo
#     si el diseño lo pide (decídelo en la lección 4).
#
# CÓMO CONSTRUIRLO (en este orden)
#   1. Escribe solo las firmas.
#
# NO VA AQUÍ
#   - Implementaciones.
#
# REFERENCIAS
#   Workbook S8 L7 · PT §8 (ArticuloRepository)
# ================================================================================================
