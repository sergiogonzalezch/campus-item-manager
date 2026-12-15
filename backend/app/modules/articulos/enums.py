# ================================================================================================
# ARCHIVO: app/modules/articulos/enums.py
# CAPA: Enums   ·   FASE: 1
# ------------------------------------------------------------------------------------------------
# FUNCIÓN
#   Valores cerrados del inventario.
#
# QUÉ VA AQUÍ
#   - EstadoOperativo: activo, en_revision, baja.
#   - CondicionArticulo: bueno, regular, danado.
#   - CondicionArticulo también la usa el módulo de préstamos: se importa desde aquí.
#
# CÓMO CONSTRUIRLO (en este orden)
#   1. Define los enums como str, Enum.
#   2. Valores sin acentos; las etiquetas con acento son solo de pantalla.
#
# NO VA AQUÍ
#   - Lógica.
#
# REFERENCIAS
#   PT §5
# ================================================================================================
