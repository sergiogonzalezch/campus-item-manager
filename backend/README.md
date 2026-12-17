# Campus Item Manager · backend

API en FastAPI. Estado: **Fase 1 completada**, con 14 endpoints, datos en memoria y sin autenticación. Fase 2 en curso.

Todos los comandos de este README se ejecutan dentro de `backend/`.

## Cómo correrlo

```bash
uv sync
cp .env.example .env              # en Windows (cmd): copy .env.example .env
uv run uvicorn app.main:app --reload
```

Abre http://127.0.0.1:8000/docs para ver y probar la documentación interactiva. Los datos viven en memoria: se pierden al reiniciar el servidor.

## Antes de cada commit

```bash
uv run ruff format . && uv run ruff check . && uv run mypy app && uv run lint-imports
```

## Organización

```text
app/
├── main.py              Aplicación, CORS, handler de errores de dominio y health check
├── core/                config (settings con prefijo CIM_), exceptions, clock
├── models/              Entidades (dataclasses) y enums.py con todos los enums
├── schemas/             Entrada y salida de la API (Pydantic)
├── filters/             Parámetros de búsqueda de los listados (Fase 2)
├── repositories/        Contratos (Protocol): qué necesita cada service del almacenamiento
├── services/            Reglas de negocio; no importan FastAPI
├── routers/             Rutas HTTP delgadas
├── infrastructure/      memory/ (repositorios de hoy), seed/ (datos iniciales) y sql/ (Fase 4)
└── api/
    ├── dependencies.py  Único lugar donde se eligen las implementaciones (repositorios y services)
    └── v1/router.py     Junta los routers
```

Cada capa tiene un archivo por entidad, con el mismo nombre en todas: `catalogs.py` (tipos de artículo, anaqueles, ubicaciones y programas), `people.py` (identidad de una persona), `borrowers.py`, `items.py` y `loans.py`. Ver ADR-0002.

Para una entidad nueva se sigue el mismo orden: `models/enums.py → models/ → schemas/ → repositories/ → infrastructure/memory/ → services/ → routers/`. Ninguna capa importa de `infrastructure/`: solo `api/dependencies.py` elige la implementación.

## Dónde leer

- `../README.md`: qué hace el sistema, ejemplo con curl, endpoints y formato de errores.
- `../docs/Instruction.md`: organización del monorepo, reglas de capas y glosario.
- `../docs/cronograma.md`: qué se construye en cada fase.
- `../docs/diagramas.md`: flujos, clases y secuencias para consultar mientras programas.
