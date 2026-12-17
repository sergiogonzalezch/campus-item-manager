# ADR-0002 · Backend organizado por capas

- **Estado:** aceptada (reemplaza la organización por módulos verticales de `Instruction.md` v1.5)
- **Fecha:** 2026-12-17
- **Fase:** 1 cerrada, antes de empezar la Fase 2

## Contexto

En la Fase 1 el backend se organizó en módulos verticales: `app/modules/<módulo>/{enums,models,schemas,repository,service,router,filters}.py`. Funciona, pero no es la estructura con la que más ha trabajado quien desarrolla el proyecto. Las carpetas globales por capa (`models/`, `schemas/`, `services/`…) son la forma más común en proyectos FastAPI. El cambio es barato ahora (unas 2 400 líneas, sin base de datos ni pruebas automáticas) y caro después de las Fases 4 y 7.

## Decisión

Organizar `app/` por capas, con un archivo por entidad en cada una:

- `models/<entidad>.py` y `models/enums.py` (todos los enums, agrupados por entidad)
- `schemas/<entidad>.py`, `filters/<entidad>.py`
- `repositories/<entidad>.py`: solo contratos (`Protocol`); las implementaciones siguen en `app/infrastructure/` (ADR-0001)
- `services/<entidad>.py`, `routers/<entidad>.py`

Las clases no cambian de nombre y el contrato HTTP no cambia.

## Alternativas consideradas

- **Mantener los módulos verticales:** todo lo de un concepto en una carpeta. Se descarta por preferencia del equipo y por familiaridad.
- **Routers en `app/api/v1/routers/`:** facilita una futura v2, pero no hay planes de una v2; `app/routers/` es más directo.
- **Repositorios con sus implementaciones en `app/repositories/memory/` y `sql/`:** se descarta para conservar ADR-0001, que separa los contratos de las implementaciones.

## Consecuencias

- Cada capa se revisa en una sola carpeta; para cambiar un concepto se abren varias carpetas, siempre con el mismo nombre de archivo.
- La dirección entre entidades ya no la marca la estructura de carpetas: `services/items.py` y `services/loans.py` son vecinos. La regla 5 de `Instruction.md` §5 (`catalogs`, `people` ← `borrowers`, `items` ← `loans`) se revisa en cada entrega.
- Las entidades futuras (`auth`, `users`, `audit`, `reports`, `assistant`) agregan un archivo en cada capa que necesiten.
- La regla de dirección se comprueba con `uv run lint-imports` (contratos en `backend/pyproject.toml`), no solo con la revisión.
- `app/api/` queda partido en dos capas: `api/v1/router.py` encima de `routers/` y `api/dependencies.py` debajo. Se mantiene así: mover `routers/` a `api/routers/` no aporta nada funcional.
- **Criterios de crecimiento:** una capa con más de unos 10 archivos se agrupa en subcarpetas por dominio (`services/reports/`). `models/enums.py` pasa a paquete `models/enums/` si supera unas 200 líneas, con un `__init__.py` que reexporta los nombres (los imports no cambian). Se revisa al empezar las Fases 5 y 8.
- **Historial de los enums:** `models/enums.py` unió cuatro archivos, y Git lo registra como nuevo. Su historial anterior se consulta con `git log -- 'backend/app/modules/*/enums.py'`.
- Archivos tocados: 30 movidos con `git mv`; 4 archivos de enums unidos en `models/enums.py`; imports de `api/` e `infrastructure/`; `Instruction.md`, `cronograma.md`, `diagramas.md`, los README y ADR-0001 (solo rutas).
