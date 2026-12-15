# ================================================================================================
# ARCHIVO: app/api/dependencies.py
# CAPA: API · Cableado de dependencias   ·   FASE: 1
#   (cambia en: F4 (sesión y unidad de trabajo), F5 (operador desde la sesión))
# ------------------------------------------------------------------------------------------------
# FUNCIÓN
#   Decidir qué instancia concreta recibe cada ruta. Es el único lugar donde se eligen
#   implementaciones.
#
# QUÉ VA AQUÍ
#   - Proveedores de repositorios: devuelven la instancia única de memoria en F1 (F4: reciben una
#     sesión de base de datos).
#   - Proveedores de services: arman cada service con los repositorios que necesita.
#   - get_operador_actual(): en F1 devuelve el operador de demostración de settings; en F5 lee la
#     sesión (RN-18).
#   - Todos son funciones pequeñas pensadas para usarse con Depends() y para poder sustituirse en
#     pruebas.
#
# CÓMO CONSTRUIRLO (en este orden)
#   1. Crea una instancia única por repositorio de memoria al importar el módulo (los datos deben
#      compartirse entre peticiones).
#   2. Escribe un proveedor por repositorio y por service.
#   3. Escribe get_operador_actual con el operador de settings.
#
# NO VA AQUÍ
#   - Reglas de negocio.
#   - Lógica de HTTP distinta a entregar dependencias.
#
# REFERENCIAS
#   Workbook S5 L5 y S6 L3 (Paso 4: dependencies.py) · PT §4.2
# ================================================================================================
