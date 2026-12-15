# Contrato generado

`schema.d.ts` **se genera**, no se escribe a mano ni se edita:

```bash
# 1) en backend/: exportar el contrato
uv run python scripts/exportar_openapi.py
# 2) en frontend/: generar los tipos
npm run api:types
```

Se versiona en git para que el frontend compile sin necesitar el backend corriendo.
Usa los tipos así: `import type { components } from './schema';` y `type Articulo = components['schemas']['ArticuloRespuesta'];`
