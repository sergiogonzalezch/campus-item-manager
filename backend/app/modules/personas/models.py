# ================================================================================================
# ARCHIVO: app/modules/personas/models.py
# CAPA: Modelo   ·   FASE: 1  (cambia en: F4 (clase base SQLAlchemy))
# ------------------------------------------------------------------------------------------------
# FUNCIÓN
#   La identidad de una persona. La comparten prestatarios (F1) y usuarios (F5).
#
# QUÉ VA AQUÍ
#   - Persona: id, nombres, primer_apellido, segundo_apellido (opcional), correo_institucional
#     (opcional).
#   - Una propiedad nombre_completo calculada, solo para mostrar.
#
# CÓMO CONSTRUIRLO (en este orden)
#   1. Define el dataclass.
#   2. No agregues campos de prestatario ni de usuario aquí.
#
# NO VA AQUÍ
#   - Matrícula, rol o contraseña (pertenecen a otros módulos).
#
# REFERENCIAS
#   PT §6 y §7 (PERSONA)
# ================================================================================================
