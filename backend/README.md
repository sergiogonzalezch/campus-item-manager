# Campus Item Manager · backend

API en FastAPI. Estado: **Fase 1 completada** y Fase 2 en curso: 22 endpoints, listados paginados con filtros, errores con `error_code` y `correlation_id`, datos en memoria y sin autenticación.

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
├── main.py              Aplicación, middleware, CORS, handlers de errores y health check
├── core/                config (prefijo CIM_), exceptions, error_handlers, pagination, clock, logging
├── middleware/          request_context.py: ID de correlación, tiempo de proceso y log por petición
├── infrastructure/      memory/ (repositorios de hoy), seed/ (datos iniciales) y sql/ (Fase 4)
├── api/
│   ├── dependencies.py  Único lugar donde se eligen las implementaciones (repositorios y services)
│   └── v1/
│       ├── router.py    Junta las rutas de los módulos
│       ├── responses.py Errores posibles de cada ruta, para la documentación de Swagger
│       └── routes/      Rutas HTTP: catalogs.py, borrowers.py, items.py, loans.py
├── enums/               Valores cerrados, un archivo por módulo (items.py, loans.py…)
├── models/              Entidades del dominio (item.py, loan.py…)
├── schemas/             Entrada y salida Pydantic (item_schemas.py…) y common.py (base compartida)
├── filters/             Filtros y paginación de cada listado (item_filters.py: ItemQuery…)
├── repositories/        Contratos Protocol (item_repository.py…)
└── services/            Reglas de negocio (item_service.py…)
scripts/
└── export_openapi.py    Escribe ../contracts/openapi.json (lo consume el frontend)
```

Los módulos son `catalogs` (tipos de artículo, anaqueles, ubicaciones y programas), `people` (identidad de una persona, que usan los prestatarios y, en la Fase 5, los usuarios), `borrowers` (prestatarios), `items` (inventario) y `loans` (entrega y devolución). Cada uno tiene un archivo por capa, en este orden: `enums → models → schemas → filters → repositories (Protocol) → infrastructure/memory/<módulo>.py → services → api/v1/routes`. Los nombres no se repiten entre capas ([ADR-0003](../docs/adr/0003-estructura-por-capas.md)). Ninguna capa de dominio importa de `infrastructure/`: solo `api/dependencies.py` elige la implementación.

## Dónde leer

- `../README.md`: qué hace el sistema, ejemplo con curl, endpoints y formato de errores.
- `../docs/Instruction.md`: organización del monorepo, reglas de capas y glosario.
- `../docs/cronograma.md`: qué se construye en cada fase.
- `../docs/diagramas.md`: flujos, clases y secuencias para consultar mientras programas.
