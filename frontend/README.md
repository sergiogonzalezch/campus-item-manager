# Campus Item Manager · frontend

Angular 22 (componentes standalone, signals, sin zone.js) con Angular Material (Material 3) y Tailwind CSS v4.

```bash
npm install
npm start          # http://localhost:4200 (el proxy envía /api al backend en :8000)
npm run build
npm test
npm run api:types  # regenera src/app/api/schema.d.ts desde ../contracts/openapi.json
```

Después de cada cambio en la API: `uv run python scripts/export_openapi.py` en `backend/` y `npm run api:types` aquí. Si el build falla tras regenerar, el contrato cambió: adapta los `*.api.ts` y las páginas.

Lee `../docs/frontend-Instruction.md` antes de empezar (y `../docs/Instruction.md` para las reglas generales del monorepo).
