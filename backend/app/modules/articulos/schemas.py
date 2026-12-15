# ================================================================================================
# ARCHIVO: app/modules/articulos/schemas.py
# CAPA: Esquema   ·   FASE: 1
# ------------------------------------------------------------------------------------------------
# FUNCIÓN
#   Contratos de entrada y salida del inventario.
#
# QUÉ VA AQUÍ
#   - ArticuloBase: nombre (hasta 90), etiqueta (hasta 30), numero_serie (hasta 50, opcional),
#     codigo_barras (hasta 50), descripcion (hasta 500), tipo_id, anaquel_id.
#   - ArticuloCrear(Base): agrega condicion_actual.
#   - ArticuloActualizar: todo opcional. No incluye estado_operativo (la baja es otro flujo, F6).
#   - ArticuloInDB(Base): agrega id, estado_operativo, condicion_actual, imagen_clave y
#     fecha_alta.
#   - ArticuloRespuesta(InDB): agrega 'disponible' calculado (PT §5.1). Ver diagrama CL-7.
#   - F2: ArticuloPagina.
#
# CÓMO CONSTRUIRLO (en este orden)
#   1. Define los tres esquemas con los límites de PT §14.3.
#   2. Rechaza campos no declarados (extra='forbid').
#   3. Ningún esquema de entrada acepta id, estado_operativo ni fecha_alta.
#
# NO VA AQUÍ
#   - Reglas que consultan datos.
#
# REFERENCIAS
#   Workbook S5 L2 y L3, S6 L5 · PT §14.3
# ================================================================================================
