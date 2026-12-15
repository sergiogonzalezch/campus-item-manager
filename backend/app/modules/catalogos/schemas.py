# ================================================================================================
# ARCHIVO: app/modules/catalogos/schemas.py
# CAPA: Esquema   ·   FASE: 1
# ------------------------------------------------------------------------------------------------
# FUNCIÓN
#   Contratos de entrada y salida de los catálogos.
#
# QUÉ VA AQUÍ
#   - CatalogoBase: texto principal (nombre o código) y descripción opcional.
#   - CatalogoInDB(Base): agrega id y activo. CatalogoRespuesta(InDB): lo que ve el cliente. Ver
#     diagrama CL-9.
#   - F2: CatalogoCrear(Base) y CatalogoActualizar (opcionales, con activo), con longitudes
#     máximas y extra='forbid'.
#   - Un Enum con los cuatro tipos de catálogo que se aceptan en la ruta (tipos-articulo,
#     anaqueles, ubicaciones, programas).
#
# CÓMO CONSTRUIRLO (en este orden)
#   1. Define el Enum de tipos de catálogo como str, Enum.
#   2. Define la respuesta común.
#   3. En F2 agrega los esquemas de entrada.
#
# NO VA AQUÍ
#   - Reglas de unicidad (van en el service).
#
# REFERENCIAS
#   Workbook S6 L3 (modelos) y L5 (validación)
# ================================================================================================
