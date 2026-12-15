# contracts/

Aquí vive `openapi.json`, el **contrato único** entre backend y frontend.

- Lo **genera el backend**: `cd backend && uv run python scripts/exportar_openapi.py` (Fase 2).
- Lo **consume el frontend**: `cd frontend && npm run api:types` genera `src/app/api/schema.d.ts`.
- Se versiona en git. Un cambio en la API aparece como cambio de este archivo en el mismo commit.

No lo edites a mano.
