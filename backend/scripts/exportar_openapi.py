# ================================================================================================
# ARCHIVO: scripts/exportar_openapi.py
# CAPA: Herramienta   ·   FASE: 2
# ------------------------------------------------------------------------------------------------
# FUNCIÓN
#   Escribir el contrato de la API en ../contracts/openapi.json sin levantar el servidor.
#
# QUÉ VA AQUÍ
#   - Importa la app de app.main y llama a app.openapi().
#   - Escribe el JSON con sangría y claves ordenadas para que los cambios en git sean legibles.
#   - Se ejecuta con: uv run python scripts/exportar_openapi.py
#
# CÓMO CONSTRUIRLO (en este orden)
#   1. Escribe el script de unas diez líneas.
#   2. Ejecútalo y revisa que el archivo contenga las rutas y los esquemas.
#   3. Después de cada cambio de API, vuelve a ejecutarlo y corre `npm run api:types` en
#      frontend/.
#
# NO VA AQUÍ
#   - Lógica de la aplicación.
#
# REFERENCIAS
#   FastAPI: app.openapi() · D-16
# ================================================================================================
