# ================================================================================================
# ARCHIVO: app/modules/personas/service.py
# CAPA: Servicio   ·   FASE: 1
# ------------------------------------------------------------------------------------------------
# FUNCIÓN
#   Reglas de persona usadas por otros módulos.
#
# QUÉ VA AQUÍ
#   - crear(datos) → Persona.
#   - obtener(id) → lanza NoEncontradoError.
#   - actualizar(id, datos) con exclude_unset (solo lo enviado).
#   - Valida que el correo no esté usado por otra persona (DuplicadoError, F2).
#
# CÓMO CONSTRUIRLO (en este orden)
#   1. Escribe crear y obtener.
#   2. Escribe actualizar solo con los campos enviados.
#
# NO VA AQUÍ
#   - Conocer prestatarios o usuarios.
#
# REFERENCIAS
#   Workbook S6 L3 (update parcial)
# ================================================================================================
