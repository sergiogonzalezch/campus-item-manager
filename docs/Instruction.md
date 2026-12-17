# Instruction.md · Monorepo «Campus Item Manager»

> **Versión 1.9 · 17 de diciembre de 2026.** Lee este archivo completo antes de abrir un editor.

---

## 1. Propósito

Este repositorio es un **monorepo** con dos aplicaciones. Este documento explica cómo está organizado y cómo trabajar el **backend** (apartados 2 a 11); el frontend tiene su propia guía en `docs/frontend-Instruction.md` y un resumen en el apartado 12. La fuente de las reglas es el **HOR** (propuesta técnica `PT §n` y documento HOF/HOR v1.1); el orden de trabajo es el de `docs/cronograma.md`.

| Carpeta | Qué es |
|---|---|
| `backend/` | API en Python con FastAPI |
| `frontend/` | Aplicación Angular 22 + PrimeNG + Tailwind |
| `contracts/` | `openapi.json`, generado por el backend. Se regenera, no se edita |
| `docs/` | Cronograma, diagramas y ADR. Se actualiza al cerrar cada fase |

**Estado de la plantilla:**

1. Los archivos de `backend/app/` (modelos, esquemas, filtros, repositorios, servicios, routers, middleware, dependencias) son **plantillas con comentarios**: dicen qué código va, en qué orden construirlo y qué no va. Todavía no contienen implementación.
2. El único código real del backend es de configuración: `app/core/config.py` (settings), `pyproject.toml`, `.env.example` y `.gitignore`. En el frontend, el código real es de configuración (`package.json`, `angular.json`, `tsconfig*`, `proxy.conf.json`, `.postcssrc.json`, `styles.css`, `environment.ts`); las demás plantillas también son solo comentarios hasta que la fase correspondiente las pida.
3. Al implementar un archivo, conserva el bloque de comentarios hasta que esté terminado y probado; después redúcelo a un docstring corto.

## 2. Requisitos previos

| Herramienta | Versión | Para qué |
|---|---|---|
| Python | 3.13 o superior | Lenguaje |
| uv | reciente | Entorno virtual y dependencias (`uv sync`, `uv run`) |
| Node.js | 22.22.3 o superior (o 24.15+) | Frontend (`npm`) |
| git | cualquiera | Un commit por entrega pequeña |
| Editor con Ruff y mypy | — | Formato y tipos mientras escribes |
| Docker | desde la Fase 3 | MySQL local y contenedores (no lo instales antes) |

## 3. Inicializar el monorepo (Fase 1, paso 0)

```bash
# 1) Entra en la carpeta del proyecto (ya está en tu equipo)
cd campus-item-manager

# 2) Repositorio único para todo el monorepo
git init
git add . && git commit -m "chore: plantilla inicial del monorepo"

# 3) Backend (todos los comandos desde backend/)
cd backend
uv sync
cp .env.example .env          # en Windows: copy .env.example .env
uv run python -c "from app.core.config import settings; print(settings.app_name, settings.api_prefix)"
uv run ruff check .           # deben pasar con las plantillas, porque solo tienen comentarios
uv run mypy app
uv run lint-imports          # reglas de capas y módulos (pyproject.toml)
cd ..

# 4) Frontend (todos los comandos desde frontend/)
cd frontend
npm install
npm run build                 # debe terminar sin errores
cd ..
```

Cuando termines `backend/app/main.py` (Fase 1, lección 2 del workbook), levanta ambos en dos terminales:

```bash
cd backend  && uv run uvicorn app.main:app --reload    # http://127.0.0.1:8000/docs
cd frontend && npm start                               # http://localhost:4200 (el proxy envía /api al backend)
```

En la Fase 1 el frontend solo se inicializa. El trabajo del frontend empieza en la Fase 2 (ver `docs/cronograma.md`, «Pista frontend»).

## 4. Estructura de carpetas

Estructura general del monorepo:

```text
campus-item-manager/
├── backend/            API (FastAPI). Árbol detallado más abajo.
├── frontend/           Aplicación Angular. Árbol en docs/frontend-Instruction.md.
├── contracts/          openapi.json (generado por el backend)
├── docs/               TODA la documentación: este archivo (Instruction.md), frontend-Instruction.md,
│                       cronograma, diagramas y adr/
├── README.md
├── .editorconfig       reglas de formato compartidas
├── .gitattributes      finales de línea LF (se edita en Windows, se ejecuta en Linux)
└── .gitignore
```

Árbol del **backend**. Cada línea indica la fase en la que **se escribe por primera vez** y su capa.

```text
backend/
├── app/
│   ├── api/
│   │   ├── v1/
│   │   │   └── router.py              # F1 · API · Agregador de routers
│   │   └── dependencies.py            # F1 · API · Cableado de dependencias
│   ├── core/
│   │   ├── config.py                  # CÓDIGO REAL (settings)
│   │   ├── error_handlers.py          # F2 · Núcleo · Traducción a HTTP
│   │   ├── exceptions.py              # F1 · Núcleo · Errores de dominio
│   │   ├── pagination.py              # F2 · Núcleo · Paginación compartida
│   │   └── clock.py                   # F1 · Núcleo · Utilidades
│   ├── infrastructure/
│   │   ├── memory/                    # F1 · Repositorios en memoria (implementan los Protocol)
│   │   │   ├── catalogs.py            # F1 · CatalogMemoryRepository
│   │   │   ├── people.py              # F1 · PersonMemoryRepository
│   │   │   ├── borrowers.py           # F1 · BorrowerMemoryRepository
│   │   │   ├── items.py               # F1 · ItemMemoryRepository
│   │   │   └── loans.py               # F1 · LoanMemoryRepository
│   │   ├── seed/
│   │   │   └── catalogs.py            # F1 · CATALOG_SEED: datos de referencia de los catálogos
│   │   └── sql/                       # F4 · Repositorios SQL (mismos nombres de archivo)
│   ├── middleware/
│   │   └── request_context.py         # F2 · Middleware
│   ├── modules/
│   │   ├── items/
│   │   │   ├── enums.py               # F1 · Enums
│   │   │   ├── filters.py             # F2 · Filtros
│   │   │   ├── models.py              # F1 · Modelo
│   │   │   ├── repository.py          # F1 · Repositorio · Contrato
│   │   │   ├── router.py              # F1 · Router
│   │   │   ├── schemas.py             # F1 · Esquema
│   │   │   └── service.py             # F1 · Servicio
│   │   ├── catalogs/
│   │   │   ├── enums.py               # F1 · Enums
│   │   │   ├── models.py              # F1 · Modelo
│   │   │   ├── repository.py          # F1 · Repositorio · Contrato
│   │   │   ├── router.py              # F1 · Router
│   │   │   ├── schemas.py             # F1 · Esquema
│   │   │   └── service.py             # F1 · Servicio
│   │   ├── people/
│   │   │   ├── models.py              # F1 · Modelo
│   │   │   ├── repository.py          # F1 · Repositorio · Contrato
│   │   │   ├── schemas.py             # F1 · Esquema
│   │   │   └── service.py             # F1 · Servicio
│   │   ├── loans/
│   │   │   ├── enums.py               # F1 · Enums
│   │   │   ├── filters.py             # F2 · Filtros
│   │   │   ├── models.py              # F1 · Modelo
│   │   │   ├── repository.py          # F1 · Repositorio · Contrato
│   │   │   ├── router.py              # F1 · Router
│   │   │   ├── schemas.py             # F1 · Esquema
│   │   │   └── service.py             # F1 · Servicio
│   │   └── borrowers/
│   │       ├── enums.py               # F1 · Enums
│   │       ├── filters.py             # F2 · Filtros
│   │       ├── models.py              # F1 · Modelo
│   │       ├── repository.py          # F1 · Repositorio · Contrato
│   │       ├── router.py              # F1 · Router
│   │       ├── schemas.py             # F1 · Esquema
│   │       └── service.py             # F1 · Servicio
│   └── main.py                        # F1 · Aplicación
├── scripts/
│   └── export_openapi.py              # F2 · Herramienta
├── .env.example                       # configuración real
├── .gitignore                         # configuración real
├── README.md                          # documentación
└── pyproject.toml                     # configuración real
```

Los apartados 5 a 9 describen el backend. Los archivos `__init__.py` existen (vacíos) en cada carpeta y no se muestran. Los módulos que aparecen después, con la misma forma, son `auth/`, `users/`, `audit/` (Fase 5), `reports/` (Fases 8 y 9) y `assistant/` (Fase 12). La carpeta `tests/` nace en la Fase 2 con la prueba de humo y crece en la Fase 7.

### Por qué módulos verticales

Cada carpeta de `app/modules/` agrupa **todo lo de un concepto del negocio** (artículos, préstamos…). Para cambiar una regla de préstamos se abre una sola carpeta. Las alternativas (carpetas globales `models/`, `services/`, `routers/`) obligan a saltar entre cinco carpetas por cada cambio. Las capas se mantienen: son los **archivos** dentro de cada módulo, con el mismo nombre en todos. Se evaluó organizar el backend por capas y se descartó (ADR-0002).

La única capa que vive fuera de los módulos es la de **implementaciones de almacenamiento** (`app/infrastructure/`). Cada módulo conserva su contrato (`repository.py`, el `Protocol` que dice qué necesita) y las clases que lo cumplen (en memoria hoy, SQL en la Fase 4) están en `infrastructure/memory/` e `infrastructure/sql/`. Lo mismo pasa con los datos iniciales: `infrastructure/seed/` los guarda y `api/dependencies.py` se los entrega al repositorio en memoria (en la Fase 4 los reutiliza `scripts/seed_catalogs.py`). Así los módulos solo contienen reglas de negocio y la Fase 4 no toca `app/modules/`. Ver ADR-0001.

## 5. Capas y regla de dependencias

| Capa | Archivo | Responsabilidad | Puede importar |
|---|---|---|---|
| **Modelos** | `models.py`, `enums.py` | Entidades del dominio y su comportamiento propio | `enums`, `core.clock` |
| **Esquemas** | `schemas.py` | Contrato de entrada y salida (Pydantic) | `enums`, `models` solo para tipos |
| **Filtros** | `filters.py` | Parámetros de búsqueda de un listado | `enums`, `core.pagination` |
| **Repositorio** | `modules/<m>/repository.py` (contrato) · `infrastructure/memory/<m>.py` · `infrastructure/sql/<m>.py` | Guardar y leer datos | `models`, `filters`, `enums` |
| **Servicios** | `service.py` | **Todas las reglas de negocio.** Lanza errores de dominio | `models`, `schemas`, contratos de repositorio, otros services por contrato |
| **Routers** | `router.py` | Traducir HTTP ↔ service. Sin reglas | `schemas`, `filters`, `service`, `api.dependencies` |
| **Ensamblado** | `api/dependencies.py`, `main.py` | Elegir implementaciones concretas | Todo lo anterior |

```text
router  →  service  →  repository (Protocol)  →  models
                ↑
   api/dependencies.py decide QUÉ implementación recibe el service
```

Reglas que no se rompen (se revisan en cada entrega):

1. **Un service nunca importa FastAPI.** Si necesitas `HTTPException`, estás en la capa equivocada: lanza un error de `core/exceptions.py`.
2. **Un router nunca contiene un `if` de negocio.** Recibe, llama al service y devuelve. Para los listados (Fase 2, D-17): los filtros viven en `filters.py` y la paginación en `core/pagination.py`; el endpoint los recibe ya construidos y validados (`filters: ItemFiltersDep, pagination: PaginationDep`, alias definidos en `api/dependencies.py`) y hace una sola llamada: `return service.list(filters, pagination)`. El router no arma filtros, no calcula `skip`/`limit` ni recorta listas: el recorte y el `total` los resuelve el repositorio con el helper de `core/pagination.py`.
3. **Un repositorio no decide.** Devuelve `None` o una lista; el service decide qué error corresponde.
4. **El service depende del contrato (`Protocol`), nunca de una implementación.** Ningún archivo de `app/modules/` importa de `app/infrastructure/`; solo `api/dependencies.py` elige qué implementación recibe cada service.
5. **Dirección entre módulos:** `catalogs` y `people` ← `borrowers` y `items` ← `loans`. Nunca al revés. Si dos módulos se necesitan entre sí, falta un tercer módulo o una interfaz.
6. **Los modelos del dominio no conocen Pydantic ni HTTP.**

Estas reglas las comprueba **`uv run lint-imports`** con los contratos de `[tool.importlinter]` en `backend/pyproject.toml`: el orden de capas dentro de cada módulo (`router → service → schemas | repository | filters → models → enums`), la dirección entre módulos (regla 5), services y modelos sin FastAPI (regla 1, solo imports directos), modelos sin Pydantic (regla 6), que solo `api/dependencies.py` importe `app/infrastructure/` (regla 4), que `app/infrastructure/` solo conozca modelos, enums y contratos (nunca services, routers, schemas, filtros ni FastAPI) y que `core/` no dependa del resto. Si un import rompe una regla, el comando falla y dice el archivo y la línea. No se agrega una excepción (`ignored_imports`) sin un ADR que la justifique.

## 6. Cómo se aplican SOLID, YAGNI, DRY y KISS aquí

| Principio | En este proyecto |
|---|---|
| **S** · Responsabilidad única | Un archivo, una razón de cambio: el router cambia si cambia la API, el service si cambia una regla, el repositorio si cambia el almacenamiento. |
| **O** · Abierto/cerrado | Un módulo nuevo (auditoría, reportes) se agrega con una línea en `api/v1/router.py`; no se edita un módulo existente. |
| **L** · Sustitución de Liskov | `ItemMemoryRepository` e `ItemSqlRepository` cumplen el mismo `Protocol`: el service y las pruebas funcionan con cualquiera. |
| **I** · Segregación de interfaces | Cada `Protocol` lista solo lo que su service usa. Los services de otros módulos reciben el contrato del repositorio, no el repositorio entero. |
| **D** · Inversión de dependencias | El service recibe el repositorio por constructor y `api/dependencies.py` lo cablea. |
| **YAGNI** | No hay Redis, Celery, microservicios, Unit of Work genérico ni cache hasta que una fase lo pida. `config.py` solo tiene los ajustes de la fase actual. |
| **DRY** | La paginación (`core/pagination.py`), los errores (`core/exceptions.py`), la hora (`core/clock.py`) y el service de catálogos (uno para los cuatro) se escriben una sola vez. |
| **KISS** | Funciones cortas, un nivel de abstracción por función. Si un método de service pasa de unas 30 líneas, extrae funciones privadas con nombre de la regla (`_check_items_available`). |

**Cuándo SÍ abstraer:** cuando existe un segundo uso real. El `Protocol` del repositorio se justifica porque en la Fase 4 hay dos implementaciones. Una clase base «por si acaso» no.

## 7. Convenciones

| Tema | Convención |
|---|---|
| Idioma del código | **Todo el código en inglés:** módulos, archivos, clases, funciones, variables, comentarios, docstrings, rutas de la API (`/api/v1/loans`), campos JSON (`borrower_id`), valores de enums (`under_review`), columnas SQL y variables de entorno (prefijo `CIM_`). Los nombres salen del glosario (apartado 13). |
| Idioma del usuario | **En español:** mensajes de error que ve el usuario (`detail`), textos de la interfaz, documentación de `docs/` y mensajes de commit. |
| Clases | `Item`; esquemas `ItemBase`, `ItemCreate`, `ItemUpdate`, `ItemInDB`, `ItemResponse`, `ItemPage` (patrón de cuatro modelos más Base; ver CL-4 a CL-9); `ItemFilters`; `ItemRepository` (Protocol), `ItemMemoryRepository`, `ItemSqlRepository`; `ItemService`. |
| Enums | `StrEnum` (Python 3.11+; equivale a `str, Enum`); miembros en MAYÚSCULAS y valores en minúsculas sin acentos (`OperationalStatus.UNDER_REVIEW = "under_review"`). |
| Fechas | Siempre en UTC con zona; la conversión a hora institucional ocurre solo al mostrar o al filtrar por día (PT §7.1). |
| Errores | Los services lanzan errores de `core/exceptions.py`; un único handler los traduce. |
| Respuestas | Siempre con `response_model`; nunca devuelvas el modelo del dominio directo. |
| Tipado | `mypy` con `disallow_untyped_defs`: toda función lleva tipos. |
| Commits | Un commit por entrega pequeña, en español, con prefijo (`feat:`, `fix:`, `docs:`, `test:`, `chore:`). Una etiqueta `faseN-completa` al terminar cada fase. |
| Decisiones | Una decisión de diseño importante → un ADR copiado de `docs/adr/0000-plantilla.md`. |

## 8. Cómo trabajar cada módulo (orden fijo)

Repite el mismo orden en `catalogs → people → borrowers → items → loans`:

1. `enums.py` (si el módulo los tiene).
2. `models.py`: dataclasses y su comportamiento propio.
3. `schemas.py`: entrada y salida.
4. `repository.py`: el `Protocol`, solo firmas.
5. `app/infrastructure/memory/<módulo>.py`: implementación mínima del `Protocol`.
6. `service.py`: **empieza por `get` y `list`, y deja `create` para después.** Dibuja cada método con el diagrama correspondiente antes de escribirlo.
7. `router.py`: rutas delgadas.
8. Cableado: proveedor en `api/dependencies.py` y una línea en `api/v1/router.py`.
9. Agrega el módulo nuevo a los contratos de `lint-imports` que enumeran módulos (`containers` y la dirección entre módulos en `backend/pyproject.toml`); si no, queda sin revisar.
10. Prueba manual en `/docs` y commit.

Ritmo sugerido de la Fase 1 (5 lecciones del workbook): `catalogs` y `main.py` en la lección 2; `borrowers` y `items` en la lección 3; `loans` en la lección 4; validación completa en la lección 5. El detalle por día está en `cronograma.md`.

## 9. Cómo evitar refactorizaciones constantes

La plantilla ya contiene los puntos de extensión. **Estos son los únicos cambios planeados sobre código ya escrito:**

| Fase | Qué cambia | Dónde | Por qué es barato |
|---|---|---|---|
| F2 | Se agregan `filters.py`, paginación, handler de errores y middleware | Archivos nuevos y una línea en `main.py` | Los services ya lanzan errores de dominio |
| F4 | Se agrega `app/infrastructure/sql/<módulo>.py` por módulo y `models.py` cambia su clase base a SQLAlchemy (`MappedAsDataclass`) | `models.py` (una línea por clase) y `api/dependencies.py` | Los campos ya llevan los nombres del ER; el service solo conoce el `Protocol` |
| F5 | `get_current_operator` pasa de devolver el operador de demostración a leer la sesión | Un solo proveedor en `api/dependencies.py` | El service ya recibe `operator_id` como parámetro |
| F6 | El servicio de préstamos envuelve la entrega en una transacción con bloqueo e idempotencia | `loans/service.py` (sección `create`) | Las validaciones ya están separadas de los cambios |

Todo lo demás se **agrega**, no se reescribe. Si en alguna fase sientes que debes reescribir un archivo, detente y revisa si alguna regla de la sección 5 se rompió.

## 10. Decisiones abiertas y puntos por confirmar


| ID | Decisión | Motivo | Si la cambias |
|---|---|---|---|
| **D-01** | «Lecciones 1 a 5» = lecciones 1 a 5 de la Semana 6 del workbook | Es la lectura que encaja con «primero el tronco CRUD». Las lecciones 6 a 8 de esa semana forman la Fase 2. | Si te referías a otra cosa (por ejemplo, las Semanas 1 a 5), se reubica la Fase 1 y el resto se recorre. |
| **D-02** | Sesión en base de datos con cookie, en vez de JWT | Es lo que dice PT §11 y permite revocar sesiones al desactivar cuentas (JWT sin almacén no puede). La Semana 9 enseña ambos. | Cambiar a JWT altera solo auth/ y las dependencias. |
| **D-03** | MySQL 8 en vez de PostgreSQL | PT §4 fija MySQL. El workbook usa PostgreSQL: los conceptos son los mismos y se anotan las diferencias. | Cambiar el motor afecta la Fase 3 y el repositorio SQL. |
| **D-04** | SQLAlchemy síncrono | KISS: las rutas son def y el volumen es institucional. La lección async se estudia sin aplicarla. | Pasar a async más tarde toca repositorios y dependencias. |
| **D-05** | Repositorio desde la Fase 1 y models.py cambia de base en la Fase 4 | Es el único cambio previsto. Evita reescribir los services cuando llegue la base. | Sin repositorio, la Fase 4 reescribe cada service. |
| **D-06** | Biblioteca de PDF por elegir en la Fase 9 | PT §4 la deja abierta hasta validar el formato. | Aislada en infrastructure/pdf_generator.py. |
| **D-07** | Proveedor del modelo de IA por elegir en la Fase 12 | PT §4 exige definir qué datos salen, retención y presupuesto. Una opción local (por ejemplo Ollama) evita enviar datos fuera. | El cliente está desacoplado. |
| **D-08** | Contrato de análisis (HOF §20, propuesta) frente al original | El HOF propone 4 temas. Las 5 consultas originales siguen disponibles como detalle. | Solo cambian las rutas del router. |
| **D-09** | Redis, Prometheus, Grafana y Sentry fuera del alcance | YAGNI: el HOR no los pide. La Semana 11 no se usa. | Se reevalúan con carga real. |
| **D-10** | Asistente en la Fase 12; migración y Google fuera de las 12 semanas | Mantiene el rango de 12 semanas. El HOR ordena migración antes que asistente: si la migración es prioritaria, intercambia la Fase 12 con E1. La interfaz web ya no es extensión: corre como pista de frontend en paralelo (D-12 a D-16). | Intercambio sin impacto técnico. |
| **D-11** | pydantic-settings desde la Fase 1 | El workbook lo introduce en la Semana 9. Usarlo desde el inicio evita reescribir config.py. | Dependencia pequeña y estable. |
| **D-12** | Monorepo simple con carpetas `backend/`, `frontend/`, `contracts/` y `docs/`, sin herramientas de monorepo (Nx, Turborepo) | Son dos aplicaciones con lenguajes distintos; el contrato compartido es un archivo OpenAPI. YAGNI: una herramienta de orquestación no aporta aquí. | Si crece a más paquetes de JavaScript se puede añadir un espacio de trabajo de npm. |
| **D-13** | Angular 22 con componentes standalone, signals y detección de cambios sin zone.js | Es la versión estable vigente y el camino que sigue la documentación; el proyecto nace sin deuda de migración. | Cambiar de versión mayor es un `ng update`. |
| **D-14** | PrimeNG como biblioteca de componentes y Tailwind CSS v4 como framework de diseño | El sistema es de administración (tablas con paginación, formularios, diálogos, gráficas): PrimeNG trae todo eso y se integra con Tailwind por capas de CSS. | Alternativa: Angular Material (menos componentes de datos). |
| **D-15** | Gráficas con Chart.js a través de `p-chart` de PrimeNG | Evita una segunda biblioteca; cubre barras, líneas, dispersión y radar. | Si se necesitan mapas de calor complejos, se evalúa ECharts. |
| **D-16** | Tipos TypeScript generados desde el OpenAPI del backend (`openapi-typescript`, ejecutado con `npx`) | El contrato se define una sola vez (DRY) y un cambio en el backend rompe el build del frontend en lugar de fallar en ejecución. | Sin esto los tipos se escriben a mano y se desincronizan. |
| **D-17** | Filtros de listado como modelos Pydantic de consulta: `class ItemFilters(BaseModel)` con `extra="forbid"` en `filters.py`, recibido en el router con `Annotated[ItemFilters, Query()]` (FastAPI 0.115+) | El filtro no importa FastAPI (regla 1); la validación vive en un solo lugar; un parámetro mal escrito responde 422; se crea igual en services, repositorios y pruebas, y `model_dump()` guarda los filtros de los informes (Fase 9, RN-31). **Al iniciar la Fase 2, antes de escribir filtros:** verificar en una prueba aparte cómo convive con la paginación en el mismo endpoint (si dos modelos con `extra="forbid"` se rechazan los parámetros entre sí) y elegir entre paginación con `Depends()` en `core/pagination.py` o un modelo combinado (`ItemQuery(ItemFilters, PaginationParams)`). **Endpoints delgados:** filtros (`filters.py`) y paginación (`core/pagination.py`) se definen en sus archivos; el router los recibe con alias de `api/dependencies.py` (`ItemFiltersDep`, `PaginationDep`) y solo llama `service.list(filters, pagination)`. | Volver a clases con `Query` en el constructor y `Depends()` (workbook S6 L6) solo cambia `filters.py` y la firma del router. |

**Inconsistencia detectada en el HOR:** el ER de `PT §7` no incluye el campo `name` de `ARTICULO`, pero `PT §14.3` exige «nombre hasta 90 caracteres». La plantilla incluye `name`. Confírmalo antes de la Fase 3 (modelo SQL).

## 11. Lista de arranque (marca al terminar)

- [ ] Carpeta `campus-item-manager/` lista, `git init` y primer commit.
- [ ] `uv sync` (en `backend/`) sin errores.
- [ ] `npm install` y `npm run build` (en `frontend/`) sin errores.
- [ ] `backend/.env` creado a partir de `.env.example`.
- [ ] `settings` se imprime correctamente.
- [ ] `ruff check .`, `mypy app` y `lint-imports` pasan.
- [ ] Leído el apartado 5 (capas) y `docs/diagramas.md` (FL-1, CL-2, CL-4, SQ-1).
- [ ] Leído `docs/cronograma.md` Fase 1 completa.
- [ ] Confirmadas las decisiones D-01, D-02, D-03, D-10 y D-14.

## 12. Frontend y contrato compartido (resumen)

La guía completa está en `docs/frontend-Instruction.md`. Lo que debes saber desde el backend:

1. **El contrato es `contracts/openapi.json`.** Cada vez que cambias un esquema, una ruta o un código de error, ejecuta `uv run python scripts/export_openapi.py` (Fase 2 en adelante) y haz commit del archivo junto con el cambio.
2. **Un cambio de API y su ajuste en el frontend van en el mismo commit** (o en dos commits consecutivos de la misma rama). Así la historia siempre compila.
3. **El formato de error es parte del contrato:** `detail`, `error_code`, `status_code` y `correlation_id`. El frontend depende de él.
4. **CORS:** en desarrollo el frontend usa un proxy (`/api` → `:8000`), así que no hay peticiones entre orígenes. Aun así `settings.cors_origins` incluye `http://localhost:4200`.
5. **Orden de trabajo por fase:** primero el backend, luego la pista frontend de esa misma fase. El frontend nunca se adelanta a un endpoint que no existe.
6. **Nombres paralelos** para encontrar rápido el equivalente:

| Backend (`backend/app/modules/<x>/`) | Frontend (`frontend/src/app/features/<x>/`) |
|---|---|
| `schemas.py` | `schema.d.ts` generado + `<x>.models.ts` (alias) |
| `filters.py` | `<x>.filters.ts` |
| `router.py` | `<x>.api.ts` (cliente HTTP) y `<x>.routes.ts` (rutas de pantalla) |
| `service.py` | las reglas **no** se repiten: viven solo en el backend |
| `core/exceptions.py` y handlers | `core/errors/` (interceptor y `AppError`) |
| middleware | interceptores y guardias |


## 13. Glosario español → inglés

Fuente única de los nombres del código. El HOR y la propuesta técnica usan los términos en español; el código usa los de la columna derecha. Si aparece un término nuevo, se agrega aquí antes de usarlo.

**Módulos y rutas**

| Español | Módulo | Ruta |
|---|---|---|
| Catálogos | `catalogs` | `/api/v1/catalogs/{type}` |
| Personas | `people` | (sin ruta propia) |
| Prestatarios | `borrowers` | `/api/v1/borrowers` |
| Artículos (inventario) | `items` | `/api/v1/items` |
| Préstamos | `loans` | `/api/v1/loans` · `/api/v1/loans/{id}/returns` |
| Usuarios · Auditoría · Reportes · Asistente | `users` · `audit` · `reports` · `assistant` | (Fases 5, 8, 9 y 12) |

**Entidades y campos**

| Español | Inglés |
|---|---|
| Persona: nombres, primer_apellido, segundo_apellido, correo_institucional, nombre_completo | `Person`: `given_names`, `first_surname`, `second_surname`, `institutional_email`, `full_name` |
| Prestatario: tipo, matrícula, programa_id, activo | `Borrower`: `type`, `institutional_id`, `program_id`, `active` |
| Tipo de artículo · Anaquel (código) | `ItemType` · `Shelf` (`code`) |
| Ubicación de uso: edificio, tipo_area | `UsageLocation`: `building`, `area_type` |
| Programa educativo | `AcademicProgram` |
| Artículo: tipo_id, anaquel_id, nombre, etiqueta, número de serie, código de barras, descripción, imagen, fecha de alta | `Item`: `item_type_id`, `shelf_id`, `name`, `asset_tag`, `serial_number`, `barcode`, `description`, `image_key`, `registered_at` |
| Estado operativo · condición actual | `operational_status` · `current_condition` |
| Préstamo: folio, prestatario, ubicación, fecha de préstamo, fecha límite, fecha de cierre | `Loan`: `loan_number`, `borrower_id`, `location_id`, `loaned_at`, `due_at`, `closed_at` |
| Detalle de préstamo: fecha y condición de entrega, fecha, condición y observación de devolución | `LoanItem`: `checked_out_at`, `checkout_condition`, `returned_at`, `return_condition`, `return_notes` |
| Servicio (de entrega o devolución) | `LoanEvent` (no `Service`, para no confundirlo con la capa) |
| Entrega · Devolución | checkout · return |
| Operador · Usuario | `operator` · `user` |

**Enums** (miembros en MAYÚSCULAS, valores en minúsculas)

| Español | Inglés |
|---|---|
| EstadoOperativo: activo, en revisión, baja | `OperationalStatus`: `active`, `under_review`, `retired` |
| CondicionArticulo: bueno, regular, dañado | `ItemCondition`: `good`, `fair`, `damaged` |
| EstadoPrestamo: activo, parcial, cerrado | `LoanStatus`: `active`, `partial`, `closed` |
| TipoServicio: entrega, devolución | `LoanEventType`: `checkout`, `return` |
| TipoPrestatario: estudiante, docente, administrativo | `BorrowerType`: `student`, `faculty`, `staff` |
| Tipos de catálogo | `CatalogType`: `item-types`, `shelves`, `locations`, `programs` |

**Capas, archivos y métodos**

| Español | Inglés |
|---|---|
| Esquemas Crear · Actualizar · InDB · Respuesta · Página | `Create` · `Update` · `InDB` · `Response` · `Page` |
| Repositorio (contrato) · en memoria · SQL | `ItemRepository` · `ItemMemoryRepository` · `ItemSqlRepository` |
| Repositorio en memoria · filtros · datos semilla | `infrastructure/memory/<módulo>.py` · `filters.py` · `infrastructure/seed/<módulo>.py` (`CATALOG_SEED`) |
| core/tiempo (`ahora_utc`) · core/paginacion · middleware/contexto_peticion | `core/clock.py` (`utc_now`) · `core/pagination.py` · `middleware/request_context.py` |
| obtener · listar · crear · actualizar · agregar · guardar · devolver · desactivar | `get` · `list` · `create` · `update` · `add` · `save` · `return_items` · `deactivate` |
| Errores de dominio | `DomainError`, `NotFoundError`, `ConflictError`, `BusinessRuleError`, `DuplicateError`, `InUseError` |
| Settings | prefijo `CIM_`; `environment` (`development` · `testing` · `production`), `timezone`, `demo_operator_id` |
