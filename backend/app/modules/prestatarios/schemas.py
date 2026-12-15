# ================================================================================================
# ARCHIVO: app/modules/prestatarios/schemas.py
# CAPA: Esquema   ·   FASE: 1
# ------------------------------------------------------------------------------------------------
# FUNCIÓN
#   Contratos de entrada y salida de prestatarios.
#
# QUÉ VA AQUÍ
#   - PrestatarioBase: tipo, matricula, programa_id opcional.
#   - PrestatarioCrear(Base): agrega persona (PersonaCrear anidada).
#   - PrestatarioActualizar: todo opcional; incluye 'activo' para desactivar y persona opcional.
#   - PrestatarioInDB(Base): agrega id, persona_id y activo.
#   - PrestatarioRespuesta(InDB): agrega persona anidada (PersonaRespuesta). Ver diagrama CL-6.
#   - F2: PrestatarioPagina (items, total, skip, limit).
#
# CÓMO CONSTRUIRLO (en este orden)
#   1. Define los esquemas con restricciones en Field.
#   2. Usa extra='forbid' y limpieza de espacios.
#   3. Valida que programa_id solo venga cuando tenga sentido (PT §7.1).
#
# NO VA AQUÍ
#   - Reglas que consultan datos (van en el service).
#
# REFERENCIAS
#   Workbook S5 L2 (nested models) y S6 L5
# ================================================================================================
