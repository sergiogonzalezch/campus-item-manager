# ================================================================================================
# ARCHIVO: app/modules/prestatarios/service.py
# CAPA: Servicio   ·   FASE: 1
# ------------------------------------------------------------------------------------------------
# FUNCIÓN
#   Reglas de prestatarios.
#
# QUÉ VA AQUÍ
#   - crear(datos): crea la Persona con PersonaService y luego el Prestatario. Matrícula repetida
#     → DuplicadoError (F2: 409).
#   - obtener(id) → NoEncontradoError. listar(filtros, paginacion).
#   - actualizar(id, datos): solo lo enviado; si trae datos de persona, delega en PersonaService.
#   - desactivar mediante actualizar(activo=False). No se borra (RN-20).
#   - Un prestatario inactivo no puede recibir préstamos (RN-02): ese chequeo lo hace el service
#     de préstamos, usando obtener().
#
# CÓMO CONSTRUIRLO (en este orden)
#   1. Escribe obtener y listar.
#   2. Escribe crear con sus dos pasos.
#   3. Escribe actualizar y la desactivación.
#
# NO VA AQUÍ
#   - Importar FastAPI.
#   - Conocer cómo se guardan los datos.
#
# REFERENCIAS
#   RN-02 · Workbook S6 L3 y L4
# ================================================================================================
