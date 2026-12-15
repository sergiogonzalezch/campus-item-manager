# ================================================================================================
# ARCHIVO: app/modules/catalogos/repository_memoria.py
# CAPA: Repositorio · Memoria   ·   FASE: 1
# ------------------------------------------------------------------------------------------------
# FUNCIÓN
#   Implementación en memoria del contrato, con diccionarios. Se conserva después para las pruebas
#   unitarias.
#
# QUÉ VA AQUÍ
#   - Un diccionario por catálogo y un contador de ID por catálogo.
#   - Los métodos del Protocol, con los mismos nombres y firmas.
#   - Un método de siembra que carga los datos de datos_semilla.py.
#
# CÓMO CONSTRUIRLO (en este orden)
#   1. Implementa cada método del Protocol.
#   2. Devuelve None cuando algo no existe: la decisión de error es del service.
#   3. Siembra los datos al construirse.
#
# NO VA AQUÍ
#   - Lanzar errores de dominio (lo hace el service).
#   - Reglas de negocio.
#
# REFERENCIAS
#   Workbook S6 L3 (service con diccionario) · PT §4.2
# ================================================================================================
