# ================================================================================================
# ARCHIVO: app/modules/prestatarios/models.py
# CAPA: Modelo   ·   FASE: 1  (cambia en: F4 (clase base SQLAlchemy))
# ------------------------------------------------------------------------------------------------
# FUNCIÓN
#   El prestatario: persona que recibe artículos.
#
# QUÉ VA AQUÍ
#   - Prestatario: id, persona_id, programa_id (opcional), tipo (TipoPrestatario), matricula
#     (texto, única), activo.
#   - La matrícula es texto, nunca número (PT §7.1).
#
# CÓMO CONSTRUIRLO (en este orden)
#   1. Define el dataclass con los campos de arriba.
#   2. El prestatario referencia a la persona por persona_id; no la copia.
#
# NO VA AQUÍ
#   - Nombres o correo (son de Persona).
#
# REFERENCIAS
#   PT §7, §7.1
# ================================================================================================
