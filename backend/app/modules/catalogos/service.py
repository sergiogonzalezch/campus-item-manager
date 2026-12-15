# ================================================================================================
# ARCHIVO: app/modules/catalogos/service.py
# CAPA: Servicio   ·   FASE: 1  (cambia en: F2 (escritura))
# ------------------------------------------------------------------------------------------------
# FUNCIÓN
#   Reglas de los catálogos: listar, obtener, crear, actualizar y desactivar.
#
# QUÉ VA AQUÍ
#   - CatalogoService recibe el repositorio por constructor.
#   - listar(tipo, solo_activos), obtener(tipo, id) → lanza NoEncontradoError si no existe.
#   - F2: crear(tipo, datos) → DuplicadoError si el valor único ya existe. actualizar y desactivar
#     → EnUsoError si hay registros que lo usan (RN-20).
#   - Un único service para los cuatro catálogos (DRY): el tipo es un parámetro.
#
# CÓMO CONSTRUIRLO (en este orden)
#   1. Escribe listar y obtener.
#   2. En F2 agrega crear, actualizar y desactivar con sus errores.
#
# NO VA AQUÍ
#   - Importar FastAPI.
#   - Saber cómo se guardan los datos.
#
# REFERENCIAS
#   RN-20 · Workbook S6 L4
# ================================================================================================
