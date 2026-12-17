# ADR-0001 · Implementaciones de repositorio en `app/infrastructure/`

- **Estado:** aceptada
- **Fecha:** 2026-12-15
- **Fase:** 1 (cierre), antes de la Fase 4

## Contexto

En la Fase 1 cada módulo tenía su contrato (`repository.py`, un `Protocol`) y su implementación en memoria (`repository_memory.py`) en la misma carpeta. La Fase 4 iba a agregar un `repository_sql.py` en cada módulo. Así, los módulos mezclarían reglas de negocio con detalles de almacenamiento: memoria, sesiones de SQLAlchemy y consultas.

## Decisión

El contrato se queda en el módulo; las implementaciones se mueven a `app/infrastructure/`: `memory/<módulo>.py` ahora y `sql/<módulo>.py` en la Fase 4. Ningún archivo de `app/modules/` importa de `app/infrastructure/`; solo `api/dependencies.py` elige la implementación.

**Ampliación (mismo día): datos semilla.** `modules/catalogs/seed_data.py` pasa a `infrastructure/seed/catalogs.py` (`CATALOG_SEED`). El repositorio en memoria ya no lo importa: lo **recibe** en su constructor (`CatalogMemoryRepository(seed=CATALOG_SEED)`, cableado en `api/dependencies.py`). Así no sabe de dónde salen los datos, y una prueba puede crearlo vacío o con datos propios. En la Fase 4, `scripts/seed_catalogs.py` reutiliza los mismos datos. Si en la Fase 3 crecen las filas de demostración, se evaluará guardarlas en archivos de datos (JSON) separados de los datos de referencia.

**Nota (2026-12-17): rutas nuevas, misma decisión.** Con ADR-0003, el backend se organiza por capas: el contrato pasa de `modules/<m>/repository.py` a `app/repositories/<entidad>_repository.py`, y ninguna capa de dominio (`enums/`, `models/`, `schemas/`, `filters/`, `repositories/`, `services/`) ni `api/v1/` importa de `app/infrastructure/`. Las implementaciones y la semilla no cambian de lugar.

## Alternativas consideradas

- **Todo en una capa `app/repositories/`** (contratos e implementaciones): agrupa por capa, pero aleja el `Protocol` del service que lo usa, y el contrato deja de pertenecer al dominio.
- **Subpaquete `modules/<m>/repository/`**: ordena los archivos, pero las implementaciones siguen dentro del módulo.
- **Dejarlo como estaba**: es lo más simple hoy, pero en la Fase 4 cada módulo tendría el doble de archivos de almacenamiento.

## Consecuencias

- Los módulos solo contienen dominio. La Fase 4 agrega archivos en `infrastructure/sql/` sin tocar `app/modules/` (salvo la clase base de `models.py`).
- Es inversión de dependencias explícita: el módulo define qué necesita y la infraestructura lo cumple (diagramas CL-2 y FL-5).
- Para ver la implementación de un módulo hay que abrir dos carpetas: `modules/<m>/` e `infrastructure/memory/<m>.py`.
- Archivos tocados: 6 movidos con `git mv` (5 repositorios y la semilla), `api/dependencies.py`, `Instruction.md`, `diagramas.md`, `cronograma.md` y los README.
