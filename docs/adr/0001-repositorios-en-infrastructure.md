# ADR-0001 · Implementaciones de repositorio en `app/infrastructure/`

- **Estado:** aceptada
- **Fecha:** 2026-12-15
- **Fase:** 1 (cierre), antes de la Fase 4

## Contexto

En la Fase 1 cada módulo (hoy, cada entidad; ver ADR-0002) tenía su contrato (`repository.py`, un `Protocol`) y su implementación en memoria (`repository_memory.py`) en la misma carpeta. La Fase 4 iba a agregar un `repository_sql.py` en cada módulo. Así, los módulos mezclarían reglas de negocio con detalles de almacenamiento: memoria, sesiones de SQLAlchemy y consultas.

## Decisión

El contrato se queda junto al dominio (hoy en `app/repositories/<entidad>.py`, ADR-0002); las implementaciones se mueven a `app/infrastructure/`: `memory/<entidad>.py` ahora y `sql/<entidad>.py` en la Fase 4. Ninguna capa de dominio (models, schemas, repositories, services, routers) importa de `app/infrastructure/`; solo `api/dependencies.py` elige la implementación.

**Ampliación (mismo día): datos semilla.** `modules/catalogs/seed_data.py` pasa a `infrastructure/seed/catalogs.py` (`CATALOG_SEED`). El repositorio en memoria ya no lo importa: lo **recibe** en su constructor (`CatalogMemoryRepository(seed=CATALOG_SEED)`, cableado en `api/dependencies.py`). Así no sabe de dónde salen los datos, y una prueba puede crearlo vacío o con datos propios. En la Fase 4, `scripts/seed_catalogs.py` reutiliza los mismos datos. Si en la Fase 3 crecen las filas de demostración, se evaluará guardarlas en archivos de datos (JSON) separados de los datos de referencia.

## Alternativas consideradas

- **Todo en una capa `app/repositories/`** (contratos e implementaciones): agrupa por capa, pero aleja el `Protocol` del service que lo usa, y el contrato deja de pertenecer al dominio.
- **Subpaquete `modules/<m>/repository/`**: ordena los archivos, pero las implementaciones siguen dentro del módulo.
- **Dejarlo como estaba**: es lo más simple hoy, pero en la Fase 4 cada módulo tendría el doble de archivos de almacenamiento.

## Consecuencias

- Las capas de dominio solo contienen dominio. La Fase 4 agrega archivos en `infrastructure/sql/` sin tocar services ni contratos (salvo la clase base de los modelos).
- Es inversión de dependencias explícita: el contrato define qué necesita y la infraestructura lo cumple (diagramas CL-2 y FL-5).
- El contrato y su implementación están en carpetas distintas: `repositories/<entidad>.py` e `infrastructure/memory/<entidad>.py`.
- Archivos tocados: 6 movidos con `git mv` (5 repositorios y la semilla), `api/dependencies.py`, `Instruction.md`, `diagramas.md`, `cronograma.md` y los README.
