# ================================================================================================
# ARCHIVO: app/modules/catalogos/repository.py
# CAPA: Repositorio · Contrato   ·   FASE: 1
# ------------------------------------------------------------------------------------------------
# FUNCIÓN
#   Definir QUÉ necesita el service de los datos, sin decir cómo se guardan (inversión de
#   dependencias).
#
# QUÉ VA AQUÍ
#   - Un Protocol con: listar(tipo, solo_activos), obtener(tipo, id), agregar(tipo, entidad),
#     actualizar(tipo, entidad).
#   - Usa los tipos de models.py en las firmas.
#
# CÓMO CONSTRUIRLO (en este orden)
#   1. Escribe el Protocol con las cuatro operaciones.
#   2. No escribas lógica: solo firmas y una línea de docstring por operación.
#
# NO VA AQUÍ
#   - Implementaciones.
#   - Reglas de negocio.
#
# REFERENCIAS
#   Workbook S8 L7 (repository pattern) · PT §4.2
# ================================================================================================
