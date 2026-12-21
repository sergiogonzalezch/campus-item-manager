# Cronograma por fases · Campus Item Manager

Versión 1.10 · 21 de diciembre de 2026 · Formato para el agente de código. La versión para lectura está en `cronograma.html`; se regenera con `python docs/tools/build_html.py` (no la edites a mano).

```yaml
proyecto: campus-item-manager
duracion_semanas: 12
fase_actual: 3
fases:
  - {n: 1, hito: H1, titulo: "Tronco CRUD en memoria", estado: completada}
  - {n: 2, hito: H1, titulo: "Endurecer, documentar y publicar el tronco", estado: completada}
  - {n: 3, hito: H2, titulo: "Modelo de datos en SQL (MySQL)", estado: en_curso}
  - {n: 4, hito: H2, titulo: "Persistencia con SQLAlchemy y Alembic", estado: pendiente}
  - {n: 5, hito: H2, titulo: "Autenticación, roles y auditoría básica", estado: pendiente}
  - {n: 6, hito: H3, titulo: "Inventario completo y préstamos transaccionales", estado: pendiente}
  - {n: 7, hito: H3, titulo: "Pruebas de integridad y concurrencia", estado: pendiente}
  - {n: 8, hito: H4, titulo: "Consultas y estadísticas", estado: pendiente}
  - {n: 9, hito: H4, titulo: "Informes, comprobantes y panel", estado: pendiente}
  - {n: 10, hito: H5, titulo: "Contenedores y CI", estado: pendiente}
  - {n: 11, hito: H5, titulo: "Seguridad y observabilidad", estado: pendiente}
  - {n: 12, hito: H5, titulo: "Asistente de IA de solo lectura y cierre", estado: pendiente}
```

## 1. Reglas de trabajo

**Las rutas de archivos de cada fase son relativas a `backend/`** (las que empiezan con `../` están en la raíz del monorepo, por ejemplo `../docs/` y `../contracts/`), salvo las de la «Pista frontend», que son relativas a `frontend/`. Estas reglas tienen prioridad sobre cualquier otra preferencia de estilo.

1. Los archivos de `backend/app/` traen plantillas con comentarios que dicen qué va en cada uno. Implementa siguiendo esas plantillas y las reglas de capas del `docs/Instruction.md`.
2. Revisa cada entrega contra los **criterios de aceptación de la fase actual**, los principios SOLID, YAGNI, DRY y KISS, y las reglas de capas del `docs/Instruction.md`.
3. Trabaja **solo en la fase actual** (`fase_actual`). No adelantes archivos ni dependencias de fases posteriores (YAGNI). No cambies de fase sin confirmar que se cumplió el checklist.
4. Respeta lo que **no** entra en la fase (sección «No incluye»). En la Fase 1 no hay consultas, estadísticas, reportes, informes ni agente.
5. Haz **un commit por paso** de la sección «Secuencia de trabajo». Mensajes en español, en infinitivo o pasado, con el número de fase: `F1: crear schemas de artículos`.
6. Si algo contradice al HOR o a la propuesta técnica (PT), dilo y pide una decisión; no lo resuelvas en silencio. Las decisiones abiertas están en la sección 5.
7. Al terminar una fase, actualiza `estado` y `fase_actual` en el bloque YAML solo si la persona lo confirma.
8. **Frontend (`frontend/`):** implementa solo lo que pida la «Pista frontend» de la fase actual, siguiendo `docs/frontend-Instruction.md` y las plantillas comentadas. No escribas tipos a mano si existen en `schema.d.ts`; no recalcules en el navegador lo que calcula el backend; no cambies el contrato del backend desde el frontend (si hace falta, pide la decisión). En la Fase 1 el frontend solo se inicializa.

**Fuentes:** `PT` = `propuesta-tecnica-sistema-prestamos.md`. `HOF` = documento HOF/HOR v1.1. `RN-xx` = reglas de negocio de PT §10. Workbook = curso «Workbook - Backend Python Developer Bootcamp» de NIEVA.

## 2. Vista general

Cada fase tiene además una **pista de frontend** (Angular) en la misma semana, descrita al final de la fase. En la Fase 1 el frontend solo se inicializa.

| Fase | Hito | Semana del workbook | Entrega |
|---|---|---|---|
| 1 | H1 | Semana 6 · lecciones 1 a 5 | Tronco CRUD en memoria |
| 2 | H1 | Semana 6 · lecciones 6 a 8 | Endurecer, documentar y publicar el tronco |
| 3 | H2 | Semana 7 · Fundamentos de PostgreSQL | Modelo de datos en SQL (MySQL) |
| 4 | H2 | Semana 8 · SQLAlchemy + Alembic | Persistencia con SQLAlchemy y Alembic |
| 5 | H2 | Semana 9 · Autenticación y Autorización | Autenticación, roles y auditoría básica |
| 6 | H3 | Semana 10 · Funciones avanzadas de FastAPI | Inventario completo y préstamos transaccionales |
| 7 | H3 | Semana 14 · Testing de aplicaciones backend | Pruebas de integridad y concurrencia |
| 8 | H4 | Semanas 7 y 10 como apoyo (sin semana propia) | Consultas y estadísticas |
| 9 | H4 | Semana 10 y Semana 13 (documentación profesional) | Informes, comprobantes y panel |
| 10 | H5 | Semana 15 · Docker, y Semana 16 · CI/CD (partes aplicables) | Contenedores y CI |
| 11 | H5 | Semana 17 · Monitoreo y Semana 18 · Seguridad y rendimiento | Seguridad y observabilidad |
| 12 | H5 | Sin semana en este workbook. Apoyo: guías de agentes de NIEVA | Asistente de IA de solo lectura y cierre |

Hitos:

- **H1** · Tronco CRUD publicado (fases 1, 2)
- **H2** · Datos persistentes y acceso seguro (fases 3, 4, 5)
- **H3** · Núcleo operativo verificado (fases 6, 7)
- **H4** · Análisis e informes (fases 8, 9)
- **H5** · Reproducible, seguro y con asistente (fases 10, 11, 12)

No hay fechas: cada fase dura una semana y el calendario empieza cuando la persona defina la fecha de inicio.

## 3. Fases

### Fase 1 · Tronco CRUD en memoria

- **Hito:** H1 · Tronco CRUD publicado
- **Workbook:** Semana 6 · lecciones 1 a 5
- **Objetivo:** Tener funcionando el tronco de la lógica del servicio de préstamos: CRUD de los recursos centrales y sus reglas de negocio, con almacenamiento en memoria.
- **Referencias:** PT §5, §6, §9.1–9.3, §10 (RN-02 a RN-11, RN-15, RN-16, RN-27, RN-28), §14.1–14.3
- **Nota:** La Fase 1 es la que fijaste: lecciones 1 a 5 de la Semana 6. Las lecciones 6 a 8 de esa semana quedan para la Fase 2 (ver D-01).

**Lecciones y cómo se aplican**

| Lección | Título en el workbook | Qué haces en este proyecto |
|---|---|---|
| 1 | Semana 6: Proyecto de la Fase 1, Task Manager API | Lees el mapa: alcance, orden de construcción y lo que queda fuera. Fijas el alcance de esta fase. |
| 2 | Setup del Proyecto y Arquitectura | Inicializas el proyecto con la plantilla (docs/Instruction.md): uv, carpetas, settings, excepciones y main con health check. |
| 3 | Endpoints CRUD: Tasks | Construyes el primer recurso completo con los cuatro modelos Create/Update/InDB/Response: artículos y prestatarios (con personas). |
| 4 | Categorías, Tags y Relaciones | Construyes préstamos y sus relaciones: prestatario y artículos deben existir (404), no disponibles (409), detalles, devolución parcial. |
| 5 | Pydantic Validation Completa | Cierras la validación: límites de campos, enums, sin duplicados, extra=forbid, campos calculados. |

**Implementa**

- Proyecto inicializado con la plantilla del docs/Instruction.md (capas modelos, servicios, routers y filtros).
- Catálogos sembrados y de solo lectura: tipos de artículo, anaqueles, ubicaciones de uso y programas educativos.
- Personas y prestatarios: alta, consulta, listado, actualización y desactivación. En este proyecto el «borrar» es desactivar, porque los registros históricos no se eliminan.
- Artículos (inventario): alta, consulta, listado simple (los filtros llegan en la Fase 2) y actualización con restricciones. La baja con historial llega en la Fase 6.
- Préstamos: entrega múltiple con folio, detalles y condición de entrega; consulta; listado simple (filtros en la Fase 2); devolución parcial con condición y observación por artículo; cierre automático.
- Servicios de entrega y devolución registrados como parte de cada operación.
- Validación completa con Pydantic: longitudes (PT §14.3), enums, sin artículos repetidos, extra=forbid.
- Errores de dominio básicos (no existe, conflicto, regla de negocio) traducidos a HTTP en un solo lugar.
- Operador de demostración fijo, entregado por una dependencia que más adelante se sustituye por la sesión.

**No incluye**

- Consultas, estadísticas, reportes e informes (Fases 8 y 9).
- El asistente o agente de IA (Fase 12).
- Base de datos, ORM y migraciones (Fases 3 y 4). Los datos viven en memoria y se pierden al reiniciar.
- Autenticación y permisos (Fase 5). Cualquiera llama a cualquier ruta.
- Paginación con total, middleware, imágenes, bajas y reactivaciones, idempotencia y auditoría.

**Secuencia de trabajo** (un commit por paso)

1. Lección 1: lee el mapa, dibuja en papel el flujo de una entrega y compáralo con el diagrama FL-2.
2. Lección 2: ejecuta los pasos del docs/Instruction.md y comprueba que GET / responde y /docs abre. Primer commit.
3. Lección 3: implementa en orden enums → modelos → esquemas → repositorio → servicio → router, primero artículos y luego prestatarios con personas.
4. Lección 4: implementa préstamos sobre los dos recursos anteriores. Valida existencia (404) y disponibilidad (409) antes de modificar nada.
5. Lección 5: endurece los esquemas y vuelve a probar los 422 con curl. Un commit por lección.

**Archivos que se tocan**

- app/main.py, app/core/config.py, app/core/exceptions.py, app/core/clock.py
- app/api/dependencies.py, app/api/v1/router.py
- app/enums/*, app/models/*, app/schemas/*, app/repositories/*, app/services/* (catalogs, people, borrowers, items, loans)
- app/api/v1/routes/*
- app/infrastructure/memory/*

**Endpoints**

- GET / (health)
- GET /api/v1/catalogs/{type}
- GET, POST /api/v1/borrowers · GET, PATCH /api/v1/borrowers/{id}
- GET, POST /api/v1/items · GET, PATCH /api/v1/items/{id}
- GET, POST /api/v1/loans · GET /api/v1/loans/{id}
- POST /api/v1/loans/{id}/returns

**Criterios de aceptación** (checklist de la fase)

- [x] Los 14 endpoints responden con el status correcto: 200, 201, 404, 409 y 422.
- [x] No se crea un préstamo con prestatario inexistente (404) ni con artículos inexistentes (404).
- [x] Un artículo con entrega pendiente, en revisión o en baja no se presta (409, RN-04 y RN-05).
- [x] Si un artículo del préstamo falla, no se guarda nada (todo o nada, RN-17).
- [x] Un préstamo sin artículos o con un artículo repetido da 422 (RN-03).
- [x] La devolución parcial deja el préstamo en «parcial»; la última lo cierra (RN-08, RN-09).
- [x] Devolver dos veces el mismo detalle da 409 (RN-07). La condición de entrega no cambia (RN-30).
- [x] Un artículo devuelto dañado pasa a «en revisión» (RN-11).
- [x] Editar un artículo prestado no cambia su condición ni su estado (RN-27).
- [x] Los services no importan nada de FastAPI. Los routers no contienen reglas de negocio.

**Entregable:** Repositorio git con un commit por lección, ejecutable con un comando y probado con curl o /docs.

**Pista frontend (Angular, en paralelo)**

- Solo se inicializa: `npm install`, `npm run build` y `npm start`. No se construye ninguna pantalla ni se edita ninguna plantilla.
- Revisar `docs/frontend-Instruction.md` y la estructura de plantillas.
- [x] `npm install` y `npm run build` terminan sin errores.
- [x] `npm start` levanta http://localhost:4200 (la página queda en blanco: aún no hay pantallas).

### Fase 2 · Endurecer, documentar y publicar el tronco

- **Hito:** H1 · Tronco CRUD publicado
- **Workbook:** Semana 6 · lecciones 6 a 8
- **Objetivo:** Cerrar el tronco con calidad de entrega: errores uniformes, paginación, filtros reutilizables, trazabilidad por petición y documentación.
- **Referencias:** PT §10 (RN-20, RN-26), §14 (formato de errores y códigos)

**Lecciones y cómo se aplican**

| Lección | Título en el workbook | Qué haces en este proyecto |
|---|---|---|
| 6 | Error Handling y Dependency Injection | Un error_code por excepción, un solo handler, paginación y filtros en un modelo Pydantic de consulta por listado (D-17). |
| 7 | Middleware y Documentación | Middleware de ID de correlación, tiempos y logging; Swagger con tags, ejemplos y errores; README. |
| 8 | Entrega del Proyecto: Task Manager API | Checklist, rúbrica y publicación en GitHub. |

**Implementa**

- Jerarquía de errores con código estable y un solo handler. Formato {detail, error_code, status_code, correlation_id} (PT §14).
- 409 de unicidad y de uso: etiqueta, código de barras, matrícula, correo y claves de catálogo únicos (RN-26); los catálogos no se borran, se desactivan, y una referencia nueva a una entrada inactiva responde 409 (RN-20).
- Paginación con skip, limit y total, definida una sola vez en core/pagination.py.
- Filtros por entidad como modelos Pydantic de consulta (D-17): `filters/<entidad>_filters.py` sin FastAPI, combinados con la paginación (`ItemQuery(ItemFilters, PaginationParams)`), recibidos en la ruta con `Annotated[..., Query()]` y consumidos por el repositorio.
- CRUD completo de catálogos: crear, actualizar y desactivar.
- Middleware de ID de correlación, tiempo de proceso y log por petición; CORS con orígenes explícitos y expose_headers.
- Swagger documentado: tags, descripciones, ejemplos que funcionan y errores posibles por ruta.
- Exportar el contrato de la API a ../contracts/openapi.json con scripts/export_openapi.py (lo consume la pista de frontend).
- README, .gitignore, publicación del monorepo en GitHub y repaso SOLID, YAGNI, DRY y KISS sobre tu propio código.

**No incluye**

- Base de datos, autenticación, pruebas automáticas, Docker, consultas, estadísticas, informes y asistente.

**Secuencia de trabajo** (un commit por paso)

1. Lección 6: mueve los errores a la jerarquía final, registra un único handler y crea pagination.py y los filtros. **Antes de los filtros**, verifica D-17 en una prueba aparte (filtros y paginación en el mismo endpoint) y anota el resultado.
2. Lección 7: agrega el middleware, completa la documentación de Swagger y escribe el README.
3. Lección 8: escribe scripts/export_openapi.py y genera el contrato, revisa el checklist de aceptación, publica en GitHub y haz una autorrevisión de principios.

**Archivos que se tocan**

- app/core/exceptions.py, app/core/error_handlers.py, app/core/pagination.py
- app/middleware/request_context.py, app/main.py
- app/filters/*, app/api/v1/routes/* (documentación)
- README.md (de backend/ y de la raíz), .gitignore
- scripts/export_openapi.py y ../contracts/openapi.json (resultado)

**Endpoints**

- POST /api/v1/catalogs/{type} · PATCH /api/v1/catalogs/{type}/{id} (una ruta por catálogo, para que cada una muestre su body; sin DELETE, RN-20)
- Los listados pasan a devolver {items, total, skip, limit}

**Criterios de aceptación** (checklist de la fase)

- [x] Todos los 404 y 409 tienen error_code y correlation_id. Los 422 conservan el formato de FastAPI.
- [x] La respuesta trae los headers X-Request-ID y X-Process-Time.
- [x] Cada listado acepta skip y limit y devuelve el total que cumple el filtro.
- [x] Un parámetro de consulta desconocido o mal escrito responde 422 (D-17).
- [x] Ningún archivo de filters/ importa FastAPI: app.filters está en el contrato «sin FastAPI» de lint-imports.
- [x] Los endpoints de listado no tienen lógica de filtros ni de paginación: reciben el modelo combinado con un alias de api/dependencies.py y hacen una sola llamada al service.
- [x] Un cambio de regla de negocio no obliga a tocar los routers.
- [x] Un clon limpio se ejecuta siguiendo solo el README.
- [x] ../contracts/openapi.json refleja todas las rutas y esquemas actuales.

**Entregable:** Hito H1: monorepo publicado, con README, contrato OpenAPI y documentación en docs/.

**Pista frontend (Angular, en paralelo)**

- Exportar el contrato de la API a `contracts/openapi.json` y generar los tipos TypeScript (`npm run api:types`).
- Armar el shell: tema de Angular Material, barra lateral y superior, ruta raíz y página 404.
- Cliente HTTP base, interceptor de errores (formato `detail`, `error_code`, `correlation_id`) y notificaciones (toasts).
- Primera pantalla de solo lectura: catálogos.
- [x] Los tipos de `schema.d.ts` coinciden con los esquemas del backend.
- [x] Un error 409 o 422 del backend se muestra como aviso legible con su ID de correlación.

### Fase 3 · Modelo de datos en SQL (MySQL)

- **Hito:** H2 · Datos persistentes y acceso seguro
- **Workbook:** Semana 7 · Fundamentos de PostgreSQL
- **Objetivo:** Tener el esquema relacional del HOR escrito, probado y poblado en MySQL, sin tocar todavía la aplicación.
- **Referencias:** PT §5, §7, §7.1, §12

**Lecciones y cómo se aplican**

| Lección | Título en el workbook | Qué haces en este proyecto |
|---|---|---|
| 1–7 | Instalación y herramientas; DDL y DML; tipos y relaciones; joins; agregaciones, subconsultas y CTEs; índices | Las lecciones están en PostgreSQL. Se aplican a MySQL 8 y se anotan las diferencias (ver D-03). |
| 8 | Entrega: Blog Platform Database | Aquí la entrega es el esquema del sistema de préstamos. |

**Implementa**

- MySQL 8 con InnoDB en un contenedor local (solo la base; la app sigue en memoria).
- DDL del ER (PT §7), con nombres en inglés: person, user, academic_program, borrower, item_type, shelf, usage_location, item, loan, loan_item, loan_event, inventory_movement y audit_event.
- Restricciones: claves únicas, claves foráneas, CHECK para los enums como texto, unicidad (loan_id, item_id), campos de devolución NULL hasta recibir.
- Índices iniciales de PT §7.1 y utf8mb4.
- Datos semilla equivalentes a los de la Fase 1 (`app/infrastructure/seed/catalogs.py`), más 30 a 50 filas de prueba.
- Consultas SQL de referencia: las cinco consultas operativas, las tres estadísticas y los indicadores de PT §12 (pendientes al corte con CTE, tiempo de devolución, vencidos).
- Diccionario de datos en ../docs/modelo-datos.md y tabla de diferencias PostgreSQL → MySQL.

**No incluye**

- SQLAlchemy, Alembic o cualquier cambio en los endpoints.
- Tablas del asistente y de sesiones (llegan con sus fases).

**Secuencia de trabajo** (un commit por paso)

1. Levanta MySQL en un contenedor y conéctate con un cliente.
2. Escribe el DDL tabla por tabla, de las que no dependen de otras a las que sí.
3. Intenta insertar datos inválidos a propósito y confirma que la base los rechaza.
4. Escribe las consultas de referencia y compáralas con resultados calculados a mano.
5. Revisa los planes con EXPLAIN y ajusta índices.

**Archivos que se tocan**

- sql/schema.sql
- sql/seed.sql
- sql/consultas_referencia.sql
- ../docs/modelo-datos.md

**Endpoints**

- Ninguno nuevo.

**Criterios de aceptación** (checklist de la fase)

- [ ] schema.sql se ejecuta sin errores sobre una base vacía.
- [ ] Cada regla de unicidad y cada CHECK se prueba con un INSERT que debe fallar.
- [ ] Las consultas de referencia dan los totales esperados sobre las semillas.
- [ ] EXPLAIN muestra uso de índice en la consulta de pendientes y en la de unidades por fecha.
- [ ] Los valores de los CHECK coinciden con los enums de la Fase 1.

**Entregable:** Esquema y semillas versionados, y diccionario de datos.

**Pista frontend (Angular, en paralelo)**

- Pantallas de Prestatarios: lista con filtros y paginación, alta, edición y desactivación.
- Componente reutilizable de tabla paginada y de barra de filtros (se reutilizan en las demás pantallas).
- [ ] Se puede dar de alta y desactivar un prestatario desde la interfaz.
- [ ] La tabla paginada no se reescribe en fases posteriores.

### Fase 4 · Persistencia con SQLAlchemy y Alembic

- **Hito:** H2 · Datos persistentes y acceso seguro
- **Workbook:** Semana 8 · SQLAlchemy + Alembic
- **Objetivo:** Reemplazar la memoria por MySQL sin cambiar el contrato de la API ni las reglas de los services.
- **Referencias:** PT §4.2, §7, §7.2

**Lecciones y cómo se aplican**

| Lección | Título en el workbook | Qué haces en este proyecto |
|---|---|---|
| 1–7 | ORM, CRUD con sesiones, relaciones, Alembic, async, repository pattern y connection pooling | Se usa SQLAlchemy síncrono (D-04). La lección async se estudia pero no se aplica. |
| 8 | Entrega: FastAPI + PostgreSQL con SQLAlchemy | Aquí la entrega es el sistema de préstamos persistido en MySQL. |

**Implementa**

- Dependencias de base de datos y database_url en settings.
- db/base.py, db/session.py, get_db y pool de conexiones.
- Los modelos de app/models/ pasan de dataclass a modelos SQLAlchemy 2.0 con los mismos nombres de campos (cambio previsto, ver docs/Instruction.md §9).
- Repositorios SQL que cumplen el mismo contrato que los de memoria.
- Unidad de trabajo (commit y rollback) entregada por dependencia.
- Alembic: migración base verificada contra sql/schema.sql de la Fase 3.
- Script idempotente para sembrar catálogos.
- Método lock_by_ids con SELECT … FOR UPDATE en orden ascendente de ID (aún sin usarse).

**No incluye**

- Autenticación, bajas, imágenes, idempotencia, pruebas automáticas y cualquier endpoint nuevo.

**Secuencia de trabajo** (un commit por paso)

1. Instala y configura la conexión. Prueba con una consulta simple.
2. Convierte un módulo (catalogos) y verifica sus endpoints antes de seguir.
3. Convierte personas, prestatarios, artículos y préstamos, en ese orden.
4. Genera la migración base y compárala con schema.sql.
5. Reinicia el servidor y comprueba que los datos persisten.

**Archivos que se tocan**

- app/db/*, app/core/config.py, app/api/dependencies.py
- app/models/* (clase base; models/__init__.py los reúne para Alembic) y app/infrastructure/sql/* (repositorios SQL)
- migrations/*, alembic.ini, scripts/seed_catalogs.py (reutiliza CATALOG_SEED de app/infrastructure/seed/)

**Endpoints**

- Ninguno nuevo. Los de la Fase 2 se comportan igual.

**Criterios de aceptación** (checklist de la fase)

- [ ] Los datos sobreviven a un reinicio.
- [ ] alembic upgrade head desde una base vacía y alembic downgrade base funcionan.
- [ ] La migración base produce las mismas tablas, claves e índices que schema.sql.
- [ ] No cambió ningún router, esquema ni filtro, y la lógica de los services quedó intacta.
- [ ] Una falla a mitad de una entrega no deja filas a medias.

**Entregable:** Aplicación persistente con migraciones versionadas.

**Pista frontend (Angular, en paralelo)**

- Pantallas de Artículos: lista con filtros, alta, edición, indicador de disponibilidad y de estado.
- Selectores de catálogos (tipo y anaquel) compartidos.
- [ ] Las reglas de unicidad (etiqueta, código de barras) se muestran junto al campo correspondiente.

### Fase 5 · Autenticación, roles y auditoría básica

- **Hito:** H2 · Datos persistentes y acceso seguro
- **Workbook:** Semana 9 · Autenticación y Autorización
- **Objetivo:** Proteger la API con sesión, roles de administrador y operador, y dejar registro de las acciones relevantes.
- **Referencias:** PT §11, §14 (auth y usuarios), RN-01, RN-18, RN-32
- **Nota:** Si prefieres JWT como en el workbook, cambia D-02 antes de empezar esta fase.

**Lecciones y cómo se aplican**

| Lección | Título en el workbook | Qué haces en este proyecto |
|---|---|---|
| 1–7 | Hashing de contraseñas, JWT, OAuth2 y FastAPI Security, RBAC, endpoints protegidos, token refresh y sesión frente a stateless | Se aplican los conceptos con sesión en base de datos y cookie (D-02). |
| 8 | Entrega: autenticación y autorización | Aquí la entrega es el acceso por roles del sistema. |

**Implementa**

- Módulo usuarios: cuenta vinculada a persona, alias único, rol, activo, hash de contraseña.
- Módulo auth: login, logout y cuenta actual. Sesión en base de datos con cookie HttpOnly, Secure y SameSite, con expiración y revocación.
- Protección CSRF en operaciones que modifican datos.
- Dependencias get_current_user y require_role. Matriz de permisos de PT §11 aplicada a los endpoints existentes.
- El operador de demostración de la Fase 1 se reemplaza por el usuario de la sesión (RN-18).
- Gestión de cuentas: crear, editar, activar y desactivar; el último administrador no se degrada (RN-32).
- Auditoría básica: tabla de eventos, servicio de registro y eventos de acceso y de cuentas.
- Script para crear el primer administrador.

**No incluye**

- Inicio de sesión con Google (propuesta futura del HOF §19).
- Refresh tokens, OAuth2 social y limitación de peticiones (Fase 11).

**Secuencia de trabajo** (un commit por paso)

1. Crea usuarios y el hash de contraseñas con un algoritmo especializado.
2. Implementa la sesión y las rutas de auth.
3. Crea las dependencias de usuario y de rol.
4. Protege los routers existentes, uno por uno, según la matriz.
5. Registra eventos de auditoría y prueba los casos de rechazo con curl.

**Archivos que se tocan**

- Archivos auth, user y audit en cada capa que los necesite (por ejemplo services/audit_service.py y api/v1/routes/audit.py)
- app/core/security.py, app/core/permissions.py
- app/api/dependencies.py (sustituye get_current_operator)
- migrations/versions/* (user, session, audit_event)

**Endpoints**

- POST /api/v1/auth/login · POST /api/v1/auth/logout · GET /api/v1/auth/me
- GET, POST /api/v1/users · PATCH /api/v1/users/{id}
- POST /api/v1/users/{id}/activation · POST /api/v1/users/{id}/deactivation

**Criterios de aceptación** (checklist de la fase)

- [ ] Sin sesión: 401. Con sesión sin permiso: 403. Cuenta inactiva: rechazada (RN-01).
- [ ] Cerrar sesión invalida el acceso; desactivar una cuenta revoca sus sesiones.
- [ ] El operador no puede dar de alta inventario ni administrar cuentas (matriz PT §11).
- [ ] El último administrador activo no puede desactivarse ni degradarse (RN-32).
- [ ] Ningún log ni respuesta contiene contraseñas, hashes ni cookies.

**Entregable:** Hito H2: API persistente y protegida por roles.

**Pista frontend (Angular, en paralelo)**

- Pantalla de inicio de sesión, almacén de sesión con signals, guardias de ruta y de rol, y menú según el rol.
- Las peticiones envían la cookie de sesión; un 401 lleva al inicio de sesión.
- [ ] Un operador no ve ni alcanza las rutas de administrador.
- [ ] Cerrar sesión limpia el estado y redirige.

### Fase 6 · Inventario completo y préstamos transaccionales

- **Hito:** H3 · Núcleo operativo verificado
- **Workbook:** Semana 10 · Funciones avanzadas de FastAPI
- **Objetivo:** Cerrar el núcleo operativo: inventario con bajas e imágenes, y préstamos con bloqueo transaccional, idempotencia y trazabilidad.
- **Referencias:** PT §7.2, §9.2–9.5, §10 (RN-04, RN-05, RN-07, RN-12 a RN-14, RN-17, RN-19, RN-25 a RN-29), §14.3, §17 Fases 2 y 3
- **Nota:** Decide antes de empezar qué pasa con `app/infrastructure/memory/`. Esta fase cambia `repositories/loan_repository.py` y agrega la unidad de trabajo, pero solo actualiza `sql/loans.py`, y la Fase 7 usa los repositorios en memoria para las pruebas unitarias. Desde la Fase 4, `api/dependencies.py` ya no los entrega, así que mypy deja de comprobar que cumplen su `Protocol` y el desfase pasaría sin aviso. Hay dos caminos. **Mantenerlos:** cada cambio de un `Protocol` actualiza también `memory/<módulo>.py`, un archivo con asignaciones tipadas (`_: LoanRepository = LoanMemoryRepository()`) hace que mypy los siga comprobando y se agrega una unidad de trabajo en memoria; a cambio, las pruebas unitarias son rápidas y sin base de datos. **Retirarlos:** se borra `memory/` y las pruebas unitarias de la Fase 7 usan dobles (`unittest.mock` o fakes pequeños); MySQL queda para las de integración, y cambia el punto «Pruebas unitarias de services con los repositorios en memoria» de la Fase 7.

**Lecciones y cómo se aplican**

| Lección | Título en el workbook | Qué haces en este proyecto |
|---|---|---|
| 1–7 | APIRouter modular, WebSockets, background tasks, StreamingResponse y uploads, eventos de ciclo de vida, middleware avanzado | Se aplican APIRouter, uploads y lifespan. WebSockets y background tasks se estudian pero no se usan (YAGNI). |
| 8 | Entrega: API con features avanzados | Aquí la entrega es el núcleo operativo. |

**Implementa**

- Bajas y reactivaciones con motivo e historial de movimientos (RN-12 a RN-14).
- Carga de imagen de artículo: formato PNG, JPG o WebP, hasta 2 MB, nombre generado y almacenamiento fuera de rutas ejecutables.
- Catálogos completos, incluidas reglas de desactivación.
- Préstamos con transacción: bloqueo ordenado con FOR UPDATE, revalidación de disponibilidad y 409 con los artículos afectados (RN-04, RN-05, RN-29).
- Idempotencia con el header Idempotency-Key y tabla propia (RN-19).
- Servicios de entrega y devolución, movimientos y auditoría dentro de la misma transacción (RN-17).
- Devolución repetida rechazada bajo bloqueo (RN-07) y cierre automático.
- lifespan: verificar base y carpeta de archivos al arrancar.

**No incluye**

- Pruebas automáticas (Fase 7), consultas, informes y asistente.

**Secuencia de trabajo** (un commit por paso)

1. Implementa bajas y reactivaciones con su historial.
2. Implementa la carga de imagen con sus validaciones.
3. Mueve la creación de préstamos a una transacción con bloqueo.
4. Agrega la idempotencia y la auditoría dentro de la transacción.
5. Prueba a mano con dos terminales intentando prestar el mismo artículo.

**Archivos que se tocan**

- Archivos de items en cada capa (bajas, imagen)
- app/services/loan_service.py y app/repositories/loan_repository.py, app/infrastructure/sql/loans.py
- app/infrastructure/storage.py, app/db/unit_of_work.py
- migrations/versions/* (idempotencia)

**Endpoints**

- POST /api/v1/items/{id}/retirements · POST /api/v1/items/{id}/reactivations
- POST /api/v1/items/{id}/image
- POST /api/v1/loans pasa a ser transaccional e idempotente (misma ruta, nuevo comportamiento)

**Criterios de aceptación** (checklist de la fase)

- [ ] Cancelar la selección no modifica nada; al confirmar se revalida (RN-29).
- [ ] Dos operadores no pueden prestar el mismo artículo.
- [ ] Una falla en cualquier paso revierte la operación completa.
- [ ] Reintentar con la misma Idempotency-Key devuelve el préstamo original; con otro contenido da 409.
- [ ] No se da de baja un artículo prestado (RN-12) y reactivar conserva el historial (RN-14).
- [ ] Una imagen con formato o tamaño no permitido se rechaza.

**Entregable:** Núcleo operativo listo para ser verificado con pruebas.

**Pista frontend (Angular, en paralelo)**

- Entrega de préstamo: selector de prestatario, ubicación y equipos (con búsqueda), resumen y confirmación.
- Devolución: formulario por artículo con condición y observación; vista del estado parcial o cerrado.
- Manejo del 409: lista de artículos no disponibles con la razón. Baja y reactivación de artículos con motivo; carga de imagen.
- [ ] Una entrega con un artículo ocupado muestra cuál y por qué, y no pierde lo capturado.
- [ ] El botón de confirmar se deshabilita durante el envío (evita doble clic).

### Fase 7 · Pruebas de integridad y concurrencia

- **Hito:** H3 · Núcleo operativo verificado
- **Workbook:** Semana 14 · Testing de aplicaciones backend
- **Objetivo:** Verificar las reglas del núcleo con pruebas repetibles, incluidas las de concurrencia contra MySQL.
- **Referencias:** PT §7.2, §17 Fase 3, RN-07, RN-17, RN-19, RN-30
- **Nota:** Se adelanta frente al orden del workbook (Semana 14) para no acumular código sin pruebas.

**Lecciones y cómo se aplican**

| Lección | Título en el workbook | Qué haces en este proyecto |
|---|---|---|
| 1–6 | Pytest, unit testing, mocking, integración con base y TestClient, cobertura, TDD y pruebas de base de datos | Se adelanta la Semana 14: las reglas de la Fase 6 necesitan pruebas antes de construir encima. |
| 7 | Entrega: Test Suite | Aquí la entrega es la suite del sistema de préstamos. |

**Implementa**

- Configuración de pytest con marcadores unit, integracion y concurrencia.
- Fixtures: base MySQL de pruebas en contenedor, TestClient, usuarios administrador y operador.
- Pruebas unitarias de services con los repositorios en memoria de la Fase 1.
- Pruebas de integración de repositorios y de la unidad de trabajo.
- Pruebas de API: autenticación, roles y códigos de error.
- Prueba de concurrencia: dos hilos intentan prestar el mismo artículo.
- Pruebas de regresión de RN-07, RN-17, RN-19 y RN-30.
- Desde esta fase, cada regla nueva se escribe con TDD.

**No incluye**

- Pruebas de carga (Fase 11) y de asistente (Fase 12).

**Secuencia de trabajo** (un commit por paso)

1. Configura pytest y las fixtures de base de datos.
2. Escribe las pruebas unitarias de las reglas RN de la Fase 1.
3. Escribe las pruebas de integración y de API.
4. Escribe la prueba de concurrencia y corrige lo que muestre.
5. Mide la cobertura de los services y cubre los huecos.

**Archivos que se tocan**

- tests/unit/*, tests/integration/*, tests/api/*
- tests/conftest.py, pyproject.toml (sección pytest)

**Endpoints**

- Ninguno.

**Criterios de aceptación** (checklist de la fase)

- [ ] pytest pasa en un entorno limpio.
- [ ] La prueba de concurrencia confirma que solo una de dos entregas simultáneas tiene éxito.
- [ ] Cobertura de services igual o mayor al 85 % (meta propuesta).
- [ ] Hay una prueba por cada RN de préstamos y devoluciones.

**Entregable:** Hito H3: núcleo operativo con suite de pruebas.

**Pista frontend (Angular, en paralelo)**

- Pruebas con Vitest de servicios API, interceptor de errores, guardias y de los componentes de entrega y devolución.
- Revisión de accesibilidad básica (foco, etiquetas, contraste) en las pantallas de préstamos.
- [ ] `npm test` pasa.
- [ ] Los formularios se pueden completar solo con teclado.

### Fase 8 · Consultas y estadísticas

- **Hito:** H4 · Análisis e informes
- **Workbook:** Semanas 7 y 10 como apoyo (sin semana propia)
- **Objetivo:** Implementar consultas de detalle y estadísticas con definiciones únicas de indicadores, filtros compartidos y salida a CSV.
- **Referencias:** PT §12, §12.1, §12.2; HOF §20 (propuesta)
- **Nota:** El contrato nuevo está en el HOF como propuesta. Si prefieres el original (/consultas y /estadisticas), solo cambian las rutas; la capa de servicio es la misma (D-08).

**Lecciones y cómo se aplican**

| Lección | Título en el workbook | Qué haces en este proyecto |
|---|---|---|
| S7 | Joins, agregaciones, subconsultas, CTEs e índices | Base de las consultas agregadas. |
| S10 | StreamingResponse | Base de la exportación CSV. |

**Implementa**

- Módulo reportes con services/report_metrics.py: una sola definición de cada indicador (PT §12), que distingue préstamos, unidades y equipos distintos.
- Repositorio de solo lectura con consultas agregadas y filtros comunes (período con inicio incluido y fin excluido en UTC, edificio, tipo).
- Los cuatro temas de análisis del HOF §20 (TEM-001 a TEM-004) con resumen y detalle paginado.
- Las cinco consultas originales como vistas de detalle dentro de los temas.
- Exportación CSV por streaming, con protección contra fórmulas.
- Indicadores nuevos: pendientes al corte, vencidos, equipos distintos, devoluciones y tiempo de devolución con n.
- Ajuste de índices con EXPLAIN.

**No incluye**

- Informes con formato y PDF (Fase 9) y asistente (Fase 12).

**Secuencia de trabajo** (un commit por paso)

1. Escribe services/report_metrics.py con las definiciones y sus pruebas con datos conocidos (TDD).
2. Implementa el repositorio de lectura tema por tema.
3. Implementa el servicio y los routers.
4. Agrega la exportación CSV.
5. Revisa los planes de ejecución.

**Archivos que se tocan**

- Archivos report en cada capa: api/v1/routes/reports.py, schemas/report_schemas.py, filters/report_filters.py, services/report_service.py, services/report_metrics.py, repositories/report_repository.py

**Endpoints**

- GET /api/v1/analytics/{topic}/summary
- GET /api/v1/analytics/{topic}/detail
- GET /api/v1/analytics/{topic}/detail.csv

**Criterios de aceptación** (checklist de la fase)

- [ ] Cada indicador coincide con un conjunto de datos conocido.
- [ ] Se distinguen préstamos, unidades y equipos distintos, y la vista muestra la fecha y la unidad usadas.
- [ ] El CSV coincide con la vista y las celdas peligrosas están escapadas.
- [ ] Los meses sin registros salen en cero; la comparación con base cero no inventa porcentajes.
- [ ] Un operador consulta; no genera informes.

**Entregable:** API de análisis verificada con datos conocidos.

**Pista frontend (Angular, en paralelo)**

- Pantallas de consultas y estadísticas con filtros compartidos, tablas y gráficas (Chart.js con un componente propio).
- Tipos de gráfica elegidos según el dato: barras, líneas, dispersión, mapa de calor si aplica; exportar a CSV.
- [ ] Los números mostrados son los del backend, sin recalcularlos en el navegador.

### Fase 9 · Informes, comprobantes y panel

- **Hito:** H4 · Análisis e informes
- **Workbook:** Semana 10 y Semana 13 (documentación profesional)
- **Objetivo:** Generar los informes y el comprobante con los mismos datos que las vistas, y dar el resumen del día.
- **Referencias:** PT §12.3, §14, RN-31; HOF §20.10

**Lecciones y cómo se aplican**

| Lección | Título en el workbook | Qué haces en este proyecto |
|---|---|---|
| S10 | StreamingResponse y background tasks | Base de la descarga de documentos. |
| S13 | Documentación profesional | Base de docs/api.md y del README final. |

**Implementa**

- Informes: general de préstamos, comprobante individual, servicios y devoluciones.
- Formatos HTML independiente (con texto escapado), CSV y PDF.
- Comprobante por folio con condición de entrega, condición y observaciones de devolución y receptor.
- Los informes guardan filtros y fecha de generación (RN-31) y reutilizan los servicios de lectura de la Fase 8.
- Resumen del día: actividad de los últimos días y estado del inventario.
- Generador PDF aislado en infrastructure/pdf_generator.py, elegido tras validar el formato (D-06).
- Documentación: ../docs/api.md y README actualizado.

**No incluye**

- El asistente de IA (Fase 12) y la migración de datos (E1).

**Secuencia de trabajo** (un commit por paso)

1. Elige la biblioteca PDF con un comprobante de prueba.
2. Implementa los informes sobre los servicios de la Fase 8.
3. Implementa el comprobante y el panel.
4. Escribe la documentación de la API.

**Archivos que se tocan**

- Archivos report de cada capa (informes)
- app/api/v1/routes/loans.py (comprobante)
- app/infrastructure/pdf_generator.py
- ../docs/api.md

**Endpoints**

- POST /api/v1/reports
- GET /api/v1/loans/{id}/receipt
- GET /api/v1/dashboard/today

**Criterios de aceptación** (checklist de la fase)

- [ ] La exportación usa exactamente los filtros y datos de su vista previa.
- [ ] El comprobante incluye condición de entrega y observaciones de devolución.
- [ ] Un operador recibe 403 al pedir informes institucionales.
- [ ] El texto de la base se escapa en HTML y las celdas CSV peligrosas se protegen.
- [ ] El PDF se revisó con una persona usuaria.

**Entregable:** Hito H4: análisis, informes y comprobantes verificables.

**Pista frontend (Angular, en paralelo)**

- Descarga de informes y comprobantes (PDF) y panel con indicadores clave.
- Estados de carga, vacíos y error en todas las pantallas de análisis.
- [ ] El comprobante de un préstamo se descarga y abre correctamente.

### Fase 10 · Contenedores y CI

- **Hito:** H5 · Reproducible, seguro y con asistente
- **Workbook:** Semana 15 · Docker, y Semana 16 · CI/CD (partes aplicables)
- **Objetivo:** Que un clon limpio se instale y corra con un comando, y que cada cambio se valide solo.
- **Referencias:** PT §4, §17 Fase 1 (aceptación de instalación)

**Lecciones y cómo se aplican**

| Lección | Título en el workbook | Qué haces en este proyecto |
|---|---|---|
| S15 | Dockerfile multi-stage, Compose, multi-contenedor, optimización y health checks | Se aplica completo. |
| S16 | GitHub Actions, pruebas y lint en CI, pre-commit, entornos y secretos | Se aplica. Render, Railway, Supabase y Upstash no aplican: el destino es institucional. |

**Implementa**

- Dockerfile multi-stage con usuario sin privilegios y health check.
- compose.yaml con app y MySQL, volúmenes, variables de entorno y espera a que la base esté sana.
- Migraciones aplicadas por un paso explícito de Compose.
- .dockerignore y .env.example completo.
- Workflow de GitHub Actions: ruff, mypy, lint-imports y pytest con MySQL de servicio.
- pre-commit con lint y formato.
- Manejo de secretos fuera del repositorio.

**No incluye**

- Despliegue en nubes públicas, Redis y observabilidad avanzada (Fase 11).

**Secuencia de trabajo** (un commit por paso)

1. Escribe el Dockerfile y optimízalo.
2. Escribe el Compose y prueba desde cero.
3. Agrega CI y confirma que corre verde.
4. Agrega pre-commit.

**Archivos que se tocan**

- Dockerfile (backend), .dockerignore, .env.example
- ../compose.yaml (backend, base de datos y frontend)
- ../.github/workflows/ci.yml, ../.pre-commit-config.yaml

**Endpoints**

- Ninguno nuevo.

**Criterios de aceptación** (checklist de la fase)

- [ ] docker compose up levanta app y base en un entorno limpio con instrucciones reproducibles.
- [ ] CI falla ante un test roto o un error de lint.
- [ ] La imagen corre sin privilegios de administrador.
- [ ] No hay secretos en el repositorio.

**Entregable:** Proyecto reproducible y con integración continua.

**Pista frontend (Angular, en paralelo)**

- Build de producción servido por nginx con proxy a `/api`; imagen Docker del frontend y servicio en `docker-compose.yml`.
- Pipeline de CI del frontend: instalar, compilar y probar.
- [ ] `docker compose up` levanta backend, base de datos y frontend.
- [ ] El CI falla si el build o las pruebas fallan.

### Fase 11 · Seguridad y observabilidad

- **Hito:** H5 · Reproducible, seguro y con asistente
- **Workbook:** Semana 17 · Monitoreo y Semana 18 · Seguridad y rendimiento
- **Objetivo:** Revisar el sistema contra riesgos conocidos y poder saber qué pasa en operación.
- **Referencias:** PT §11, §14, §18, §19

**Lecciones y cómo se aplican**

| Lección | Título en el workbook | Qué haces en este proyecto |
|---|---|---|
| S17 | Logging estructurado, health checks, errores y alertas (conceptos) | Se aplican logs y health checks. Prometheus, Grafana y Sentry quedan como opcionales (D-09). |
| S18 | OWASP API Top 10, validación, CORS/CSRF/XSS y cabeceras, secretos, pruebas de carga | Se aplica como revisión del sistema completo. |

**Implementa**

- Logs estructurados en JSON con ID de correlación y sin datos sensibles.
- Endpoints de salud y de disponibilidad que verifican la base.
- Limitación de intentos en login (429, PT §14).
- Cabeceras de seguridad y revisión de CORS y CSRF.
- Checklist OWASP API Top 10 aplicado a cada módulo: autorización por objeto, asignación masiva, exposición de datos.
- Revisión de la carga de imágenes y de la exportación CSV y HTML.
- Análisis de dependencias con pip-audit.
- Prueba de carga ligera sobre la creación de préstamos.

**No incluye**

- Dashboards externos y alertas (opcionales), asistente.

**Secuencia de trabajo** (un commit por paso)

1. Estructura los logs.
2. Agrega salud y disponibilidad.
3. Recorre el checklist OWASP módulo por módulo y corrige.
4. Ejecuta la prueba de carga y revisa los tiempos.

**Archivos que se tocan**

- app/core/logging.py, app/middleware/*
- app/core/security (cabeceras y límites)
- ../docs/security.md (checklist)

**Endpoints**

- GET /health · GET /ready

**Criterios de aceptación** (checklist de la fase)

- [ ] Ningún log contiene contraseñas, cookies ni claves.
- [ ] Cada petición se puede seguir por su ID de correlación en los logs.
- [ ] Los intentos excesivos de login reciben 429.
- [ ] El checklist OWASP queda completo, con una nota por punto.
- [ ] pip-audit sin vulnerabilidades altas sin resolver.

**Entregable:** Documento de seguridad y sistema observable.

**Pista frontend (Angular, en paralelo)**

- Cabeceras de seguridad en nginx (CSP, X-Frame-Options, etc.) y revisión de entradas que se muestran como HTML.
- Registro de errores del navegador con el ID de correlación; presupuestos de tamaño del bundle.
- [ ] La CSP no rompe la app; no hay `innerHTML` con datos del usuario.

### Fase 12 · Asistente de IA de solo lectura y cierre

- **Hito:** H5 · Reproducible, seguro y con asistente
- **Workbook:** Sin semana en este workbook. Apoyo: guías de agentes de NIEVA
- **Objetivo:** Agregar el asistente para administradores con herramientas cerradas de lectura y cerrar el proyecto con documentación.
- **Referencias:** PT §13, §17 Fase 6
- **Nota:** Si falta tiempo, prioriza cuatro herramientas: summarize_loans, query_service_events, query_pending y compare_periods. Las gráficas pasan a extensión.

**Lecciones y cómo se aplican**

| Lección | Título en el workbook | Qué haces en este proyecto |
|---|---|---|
| G1 | Guía de Fundamentos de Agentes y Tool Calling | Base del ciclo pregunta, herramienta, respuesta. |
| G2 | Guía para Construir Agentes de AI | Base del servicio del asistente. |
| G3 | Guía de Seguridad y Sandboxing de Agentes | Base de los controles de PT §13.4. |

**Implementa**

- Módulo asistente: conversaciones, mensajes y ejecuciones de herramienta, con sus migraciones.
- Cliente del modelo desacoplado del proveedor (D-07).
- Registro cerrado de herramientas (PT §13.2) que reutiliza los servicios de la Fase 8: summarize_loans, query_service_events, query_pending, compare_periods, group_loans, query_item_history y prepare_chart.
- Autorización de administrador en cada petición y en cada herramienta; conversaciones propias.
- Límites de filas, rango, llamadas por turno y duración. Sin SQL libre. Datos de la base tratados como datos, nunca como instrucciones.
- Trazabilidad de cada ejecución.
- Cierre: ADRs de las decisiones tomadas, guía de uso, guía de recuperación y retrospectiva.

**No incluye**

- Base vectorial, escritura de datos por el asistente y proveedor sin acuerdo de tratamiento de datos.

**Secuencia de trabajo** (un commit por paso)

1. Define las tablas y el cliente del modelo.
2. Implementa las herramientas de menor a mayor complejidad.
3. Implementa el servicio y las rutas.
4. Prueba con preguntas ambiguas, vacías y con intentos de inyección.
5. Escribe la documentación de cierre.

**Archivos que se tocan**

- Archivos assistant en cada capa que los necesite; sus herramientas, en services/assistant_tools/
- ../docs/assistant-ai.md, ../docs/adr/*

**Endpoints**

- POST, GET /api/v1/assistant/conversations
- POST, GET /api/v1/assistant/conversations/{id}/messages

**Criterios de aceptación** (checklist de la fase)

- [ ] Un operador no accede al módulo; un administrador no ve conversaciones ajenas.
- [ ] Todas las cifras salen de una herramienta ejecutada y registrada.
- [ ] Las preguntas ambiguas piden aclaración y los fallos no producen cifras inventadas.
- [ ] Contenido hostil guardado en la base no altera las herramientas.

**Entregable:** Hito H5: sistema con asistente de lectura y documentación de cierre.

**Pista frontend (Angular, en paralelo)**

- Panel de chat del asistente, visible solo para administradores: mensajes, indicador de trabajo y errores.
- Revisión final: textos, accesibilidad, rutas huérfanas y limpieza.
- [ ] Un operador no ve el panel del asistente.
- [ ] Las respuestas se muestran como texto, nunca como HTML sin sanear.

## 4. Semanas del workbook y su uso

| Semana | Tema | Se usa en | Uso |
|---|---|---|---|
| 1 a 5 | Fundamentos previos (backend, Python, HTTP/REST, FastAPI, FastAPI intermedio) | Prerrequisito de la Fase 1 | Se asume estudiado |
| 6 | Task Manager API (Fase 1 del bootcamp) | Fases 1 y 2 | Se aplica completa |
| 7 | Fundamentos de PostgreSQL | Fase 3 (y apoyo en la 8) | Se aplica sobre MySQL |
| 8 | SQLAlchemy + Alembic | Fase 4 | Se aplica (síncrono) |
| 9 | Autenticación y autorización | Fase 5 | Se aplica (sesión) |
| 10 | Funciones avanzadas de FastAPI | Fases 6, 8 y 9 | Parcial |
| 11 | Redis y estrategias de caché | — | No se usa (YAGNI) |
| 12 y 13 | Proyecto Blog Platform (Fase 2 del bootcamp) | Referencia de patrones; Semana 13 apoya la Fase 9 | Referencia |
| 14 | Testing de aplicaciones backend | Fase 7 | Se adelanta |
| 15 | Docker y contenedorización | Fase 10 | Se aplica |
| 16 | CI/CD y despliegue | Fase 10 | Parcial |
| 17 | Monitoreo y observabilidad | Fase 11 | Parcial |
| 18 | Seguridad y rendimiento | Fase 11 | Se aplica |
| 19 a 21 | Diseño de sistemas y Capstone | Apoyo de la Fase 12 (ADRs) | Referencia |

## 5. Decisiones abiertas o tomadas por defecto

Cada una tiene un valor por defecto que el agente puede asumir hasta que la persona decida otra cosa.

| ID | Decisión | Motivo | Si cambia |
|---|---|---|---|
| D-01 | «Lecciones 1 a 5» = lecciones 1 a 5 de la Semana 6 del workbook | Es la lectura que encaja con «primero el tronco CRUD». Las lecciones 6 a 8 de esa semana forman la Fase 2. | Si te referías a otra cosa (por ejemplo, las Semanas 1 a 5), se reubica la Fase 1 y el resto se recorre. |
| D-02 | Sesión en base de datos con cookie, en vez de JWT | Es lo que dice PT §11 y permite revocar sesiones al desactivar cuentas (JWT sin almacén no puede). La Semana 9 enseña ambos. | Cambiar a JWT altera solo auth/ y las dependencias. |
| D-03 | MySQL 8 en vez de PostgreSQL | PT §4 fija MySQL. El workbook usa PostgreSQL: los conceptos son los mismos y se anotan las diferencias. | Cambiar el motor afecta la Fase 3 y el repositorio SQL. |
| D-04 | SQLAlchemy síncrono | KISS: las rutas son def y el volumen es institucional. La lección async se estudia sin aplicarla. | Pasar a async más tarde toca repositorios y dependencias. |
| D-05 | Repositorio desde la Fase 1 y los modelos de `models/` cambian de base en la Fase 4 | Es el único cambio previsto. Evita reescribir los services cuando llegue la base. | Sin repositorio, la Fase 4 reescribe cada service. |
| D-06 | Biblioteca de PDF por elegir en la Fase 9 | PT §4 la deja abierta hasta validar el formato. | Aislada en infrastructure/pdf_generator.py. |
| D-07 | Proveedor del modelo de IA por elegir en la Fase 12 | PT §4 exige definir qué datos salen, retención y presupuesto. Una opción local (por ejemplo Ollama) evita enviar datos fuera. | El cliente está desacoplado. |
| D-08 | Contrato de análisis (HOF §20, propuesta) frente al original | El HOF propone 4 temas. Las 5 consultas originales siguen disponibles como detalle. | Solo cambian las rutas del router. |
| D-09 | Redis, Prometheus, Grafana y Sentry fuera del alcance | YAGNI: el HOR no los pide. La Semana 11 no se usa. | Se reevalúan con carga real. |
| D-10 | Asistente en la Fase 12; migración y Google fuera de las 12 semanas | Mantiene el rango de 12 semanas. El HOR ordena migración antes que asistente: si la migración es prioritaria, intercambia la Fase 12 con E1. La interfaz web ya no es extensión: corre como pista de frontend en paralelo (D-12 a D-16). | Intercambio sin impacto técnico. |
| D-11 | pydantic-settings desde la Fase 1 | El workbook lo introduce en la Semana 9. Usarlo desde el inicio evita reescribir config.py. | Dependencia pequeña y estable. |
| D-12 | Monorepo simple con carpetas `backend/`, `frontend/`, `contracts/` y `docs/`, sin herramientas de monorepo (Nx, Turborepo) | Son dos aplicaciones con lenguajes distintos; el contrato compartido es un archivo OpenAPI. YAGNI: una herramienta de orquestación no aporta aquí. | Si crece a más paquetes de JavaScript se puede añadir un espacio de trabajo de npm. |
| D-13 | Angular 22 con componentes standalone, signals y detección de cambios sin zone.js | Es la versión estable vigente y el camino que sigue la documentación; el proyecto nace sin deuda de migración. | Cambiar de versión mayor es un `ng update`. |
| D-14 | Angular Material (Material 3) como biblioteca de componentes y Tailwind CSS v4 para maquetación | Es la biblioteca oficial de Angular, sale junto con cada versión del framework y tiene licencia MIT. Cubre lo que pide un sistema de administración: tabla con paginador y ordenación, formularios, diálogos, selector de fecha, autocompletado y avisos. Tailwind usa los colores del tema (`--mat-sys-*`), así que también sigue el modo oscuro. | Cambio del 21 de diciembre de 2026: sustituye a PrimeNG, que desde la v22 exige una clave de licencia comercial (PrimeUI) y muestra un aviso si no la tiene. Se evaluaron también PrimeNG 21 (MIT, sin evolución), NG-ZORRO y Spartan/ui. |
| D-15 | Gráficas con Chart.js desde un componente propio de `shared/ui` | Angular Material no trae gráficas; un envoltorio pequeño evita otra dependencia y cubre barras, líneas, dispersión y radar. | Si se necesitan mapas de calor complejos, se evalúa ECharts. |
| D-16 | Tipos TypeScript generados desde el OpenAPI del backend (`openapi-typescript`, ejecutado con `npx`) | El contrato se define una sola vez (DRY) y un cambio en el backend rompe el build del frontend en lugar de fallar en ejecución. | Sin esto los tipos se escriben a mano y se desincronizan. |
| D-17 | Filtros de listado como modelos Pydantic de consulta: `class ItemFilters(BaseModel)` con `extra="forbid"` en `filters/item_filters.py`, recibido en la ruta con `Annotated[ItemFilters, Query()]` (FastAPI 0.115+) | El filtro no importa FastAPI (regla 1); la validación vive en un solo lugar; un parámetro mal escrito responde 422; se crea igual en services, repositorios y pruebas, y `model_dump()` guarda los filtros de los informes (Fase 9, RN-31). **Verificado al iniciar la Fase 2:** dos modelos con `extra="forbid"` en la misma ruta se rechazan los parámetros entre sí (FastAPI entrega toda la query a cada modelo: `?limit=5` da 422 en `ItemFilters`). Se usa **un modelo combinado por listado**, `ItemQuery(ItemFilters, PaginationParams)`: un error de escritura, un `limit` fuera de rango o un enum inválido dan 422, `?ids=1&ids=2` llega como lista y el OpenAPI queda limpio. **Endpoints delgados:** filtros (`filters/`) y paginación (`core/pagination.py`) se definen en sus archivos; la ruta recibe el modelo combinado con un alias de `api/dependencies.py` (`ItemQueryDep`) y hace una sola llamada: `ItemPage.from_domain(service.list(query))`. | Volver a clases con `Query` en el constructor y `Depends()` (workbook S6 L6) solo cambia `filters/` y la firma de la ruta. |

## 6. Extensiones fuera de las 12 semanas

- **E1 · Migración de datos desde el sistema PHP.** Requiere acceso a los datos del sistema original (PT §16). Se planea cuando exista ese acceso.
- **E2 · Interfaz web del prototipo estático.** Reemplazada por la pista de frontend Angular dentro del plan. El prototipo v0.7 queda como referencia visual.
- **E3 · Inicio de sesión con Google.** Propuesta del HOF §19. Se apoya en la Fase 5.
- **E4 · Piloto, corte y operación.** PT §17 Fase 8. Depende de E1 y E2.
- **E5 · Gráficas del asistente.** prepare_chart y comparaciones visuales, si se recortó en la Fase 12.

