# ================================================================================================
# FILE: scripts/export_openapi.py
# LAYER: Tool   ·   PHASE: 2
# ------------------------------------------------------------------------------------------------
# PURPOSE
#   Write the API contract to ../contracts/openapi.json without starting the server.
#
# WHAT GOES HERE
#   - Import the app from app.main and call app.openapi().
#   - Write the JSON indented and with sorted keys so git diffs stay readable.
#   - Run it with: uv run python scripts/export_openapi.py
#
# HOW TO BUILD IT (in this order)
#   1. Write the script (about ten lines).
#   2. Run it and check that the file contains the routes and schemas.
#   3. After every API change, run it again and run `npm run api:types` in frontend/.
#
# WHAT DOES NOT GO HERE
#   - Application logic.
#
# REFERENCES
#   FastAPI: app.openapi() · D-16
# ================================================================================================
