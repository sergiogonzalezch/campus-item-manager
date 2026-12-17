# ADR-0002 · Backend organizado por capas

- **Estado:** rechazada; reemplazada por ADR-0003, que adopta las capas con nombres de archivo únicos
- **Fecha:** 2026-12-17
- **Fase:** 1 cerrada, antes de empezar la Fase 2

## Contexto

El backend está organizado en módulos verticales: `app/modules/<módulo>/{enums,models,schemas,repository,service,router,filters}.py` (`Instruction.md` §4). Se propuso cambiarlo a carpetas globales por capa (`app/models/`, `app/schemas/`, `app/filters/`, `app/repositories/`, `app/services/`, `app/routers/`, con un archivo por entidad), porque es la estructura más común en proyectos FastAPI y la más familiar para el equipo.

## Decisión

Se mantienen los **módulos verticales**. Se priorizó mantener cada concepto del negocio (artículos, préstamos…) en una sola carpeta.

La estructura por capas llegó a implementarse y documentarse (commits `340d9da` y `18ad632`) y se revirtió después (`f282d8a`), sin cambios de comportamiento en ninguno de los dos sentidos.

## Alternativas consideradas

- **Estructura por capas** (la propuesta): cada capa se revisa en una sola carpeta, pero un cambio en un concepto obliga a abrir varias carpetas, y la dirección entre entidades vecinas (`services/items.py` junto a `services/loans.py`) ya no la marca la estructura.
- **Módulos verticales** (se mantiene): todo lo de un concepto en una carpeta; las capas son los archivos de cada módulo, con el mismo nombre en todos.

## Consecuencias

- `Instruction.md` §4 y §5 siguen describiendo los módulos verticales, y ADR-0001 sigue vigente: contratos en el módulo e implementaciones en `app/infrastructure/`.
- Del intento se conservó **import-linter**, adaptado a módulos (`246e114`, `c89ecbd`): `uv run lint-imports` comprueba las capas dentro de cada módulo y la dirección entre módulos.
- Esta decisión se reconsidera solo ante una razón nueva (por ejemplo, un cambio de equipo o de herramientas), no por preferencia.
