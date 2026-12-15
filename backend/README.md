# Campus Item Manager · backend

Estado: **Fase 1** del cronograma. Datos en memoria, sin autenticación.

## Cómo correrlo

```bash
uv sync
cp .env.example .env
uv run uvicorn app.main:app --reload
```

Abre http://127.0.0.1:8000/docs para ver la documentación interactiva.

## Dónde leer

- `../docs/Instruction.md`: cómo está organizado el monorepo y las reglas de trabajo del backend.
- `../docs/cronograma.md`: qué se construye en cada fase.
- `../docs/diagramas.md`: flujos, clases y secuencias para consultar mientras programas.

Todos los comandos de este README se ejecutan dentro de `backend/`.

Este README crece en la Fase 2 (tabla de endpoints, formato de errores y decisiones de diseño).
