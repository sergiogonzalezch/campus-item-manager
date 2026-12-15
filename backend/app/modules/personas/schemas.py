# ================================================================================================
# ARCHIVO: app/modules/personas/schemas.py
# CAPA: Esquema   ·   FASE: 1
# ------------------------------------------------------------------------------------------------
# FUNCIÓN
#   Contratos de datos de persona, reutilizados dentro de prestatarios y usuarios.
#
# QUÉ VA AQUÍ
#   - PersonaBase: nombres y primer_apellido obligatorios; segundo_apellido y correo opcionales,
#     con longitudes máximas y formato de correo.
#   - PersonaCrear(PersonaBase): sin campos extra.
#   - PersonaActualizar: los mismos campos, todos opcionales.
#   - PersonaInDB(PersonaBase): agrega id.
#   - PersonaRespuesta(PersonaInDB): agrega nombre_completo calculado. Ver diagrama CL-5.
#
# CÓMO CONSTRUIRLO (en este orden)
#   1. Define los tres esquemas con Field y extra='forbid'.
#   2. Normaliza espacios (strip) con la configuración del modelo.
#
# NO VA AQUÍ
#   - Campos del prestatario.
#
# REFERENCIAS
#   Workbook S5 L2 y L3 · PT §7.1
# ================================================================================================
