# ADR-0003 · Backend organizado por capas, con nombres de archivo únicos

- **Estado:** aceptada (reemplaza a ADR-0002)
- **Fecha:** 2026-12-17
- **Fase:** 1 cerrada, antes de empezar la Fase 2

## Contexto

ADR-0002 rechazó organizar el backend por capas después de un primer intento (`340d9da`, revertido en `f282d8a`), y pidió una razón nueva para volver a decidir. El intento tuvo estos problemas:

1. **Nombres repetidos:** había un `items.py` en cada capa, así que hizo falta una regla de imports con la ruta completa y etiquetas locales en el editor (`87207be`).
2. **Enums juntos:** todos los enums quedaron en un solo `models/enums.py`, y ya se pedían reglas para partirlo (`087d187`).
3. **Dirección entre módulos:** la estructura ya no mostraba la dirección `catalogs, people ← borrowers, items ← loans`, porque `services/items.py` quedaba junto a `services/loans.py`.
4. **`api/` partido:** `routers/` quedaba entre `api/v1/` y `api/dependencies.py`.

Las razones nuevas son tres:

- **Familiaridad:** es la estructura que usa el curso de FastAPI y la que el equipo conoce.
- **Estudio por capa:** los modelos, enums y services, que escribe el autor de las reglas de negocio, quedan en tres carpetas que se estudian y revisan juntas.
- **Fase 4:** `app/models/` reúne todos los modelos SQLAlchemy en un paquete, que es lo que importa el autogenerate de Alembic.

## Decisión

El backend se organiza por capa, con un archivo por módulo en cada capa y **nombres que no se repiten entre capas**:

| Capa | Archivo |
|---|---|
| Enums | `app/enums/<módulo>.py` (`items.py`) |
| Modelos | `app/models/<entidad>.py` (`item.py`) |
| Esquemas | `app/schemas/<entidad>_schemas.py` |
| Filtros | `app/filters/<entidad>_filters.py` |
| Contratos de repositorio | `app/repositories/<entidad>_repository.py` |
| Services | `app/services/<entidad>_service.py` |
| Rutas | `app/api/v1/routes/<módulo>.py` |

Cómo se resuelve cada problema del primer intento:

1. Los sufijos de capa (`_schemas`, `_repository`, `_service`…) hacen que ninguna pestaña ni búsqueda se confunda.
2. Los enums tienen su propia capa, con un archivo por módulo.
3. La dirección entre módulos la comprueba `lint-imports`: un contrato `forbidden` por módulo, con la lista de sus archivos.
4. Las rutas viven en `api/v1/routes/`, así que todo lo HTTP queda en `api/`.

ADR-0001 sigue vigente: los contratos están en `repositories/` y las implementaciones en `app/infrastructure/`.

## Alternativas consideradas

- **Módulos verticales** (la estructura anterior, ADR-0002): todo lo de un concepto en una carpeta y la dirección visible en la estructura. Pero los archivos del mismo tipo quedan repartidos en cinco carpetas, y la Fase 4 tiene que reunir los modelos de cada módulo para Alembic.
- **Capas con el mismo nombre de archivo** (el primer intento): es más corto de escribir, pero tiene los problemas 1 a 4.

## Consecuencias

- Para cambiar un concepto (préstamos) se abren varias carpetas, aunque los nombres de archivo dicen a qué capa pertenecen.
- La dirección entre módulos ya no la muestra la estructura: depende de `lint-imports` (el hook de pre-commit y, desde la Fase 10, el CI).
- Cada módulo nuevo (Fases 5, 8, 9 y 12) agrega un archivo en cada capa que necesite y sus archivos a los contratos de `backend/pyproject.toml` (`Instruction.md` §8, paso 9). Si una capa pasa de unos 10 archivos, se evalúa agruparla en subcarpetas.
- Sin cambios de comportamiento: el OpenAPI es idéntico y la prueba de punta a punta (14 endpoints) responde igual que antes del cambio.
- Archivos tocados: 35 movidos con `git mv`, los imports de `api/`, `infrastructure/`, models y services (solo las líneas de import), `pyproject.toml` (11 contratos), `Instruction.md`, `cronograma.md`, `diagramas.md`, los README, ADR-0001 y ADR-0002.
