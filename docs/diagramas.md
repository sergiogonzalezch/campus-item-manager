# Diagramas · Campus Item Manager

> Versión 1.4 · 17 de diciembre de 2026. Para consultar mientras programas. Cada diagrama tiene un ID (por ejemplo **FL-2**) que las plantillas y el cronograma citan.
> Los diagramas están en Mermaid: se ven en GitHub, GitLab, VS Code (extensión Markdown Preview Mermaid) y Obsidian. La versión `diagramas.html` los trae ya dibujados (funciona sin conexión) y se regenera con `python docs/tools/build_html.py`, que necesita Node.js y Chrome.

## Índice

| ID | Diagrama | Úsalo cuando |
|---|---|---|
| [FL-1](#fl-1) | Ciclo de una petición por capas | Antes de escribir cualquier ruta: te recuerda qué hace cada capa y por dónde viaja un error. |
| [FL-2](#fl-2) | Entrega de préstamo: validaciones antes de guardar | Mientras programas `LoanService.create` (Fase 1, lección 4). Cada rombo es un `if` del service. |
| [FL-3](#fl-3) | Devolución total o parcial | Mientras programas `LoanService.return_items`. Cubre el caso parcial y el cierre. |
| [FL-4](#fl-4) | Orden para construir un módulo | Cada vez que abras un módulo nuevo. Es el mismo orden para todos. |
| [FL-5](#fl-5) | Dependencias permitidas entre capas y módulos | Cuando dudes si un `import` es válido. |
| [FL-6](#fl-6) | Contrato compartido entre backend y frontend | Cada vez que cambias la API: te dice qué regenerar y en qué orden. |
| [FL-7](#fl-7) | Capas del frontend | Al crear una pantalla nueva en Angular: qué archivo llama a cuál. |
| [CL-1](#cl-1) | Modelo de dominio | Al escribir los modelos de `models/` en la Fase 1 y al diseñar las tablas de la Fase 3. |
| [CL-2](#cl-2) | Capas de un módulo con repositorio intercambiable | Al decidir quién depende de quién. Es el diagrama más importante para evitar refactorizar. |
| [CL-3](#cl-3) | Jerarquía de errores de dominio | Al escribir `core/exceptions.py` y al decidir qué error lanzar en un service. |
| [CL-4](#cl-4) | Patrón de esquemas por recurso (Base, Create, Update, InDB, Response) | Al escribir cualquier archivo de `schemas/`. Evita mezclar entrada, salida y modelo. |
| [CL-5](#cl-5) | Esquemas de Persona | Al escribir `schemas/person_schemas.py`. Es el esquema más simple: úsalo de ejemplo para los demás. |
| [CL-6](#cl-6) | Esquemas de Prestatario | Al escribir `schemas/borrower_schemas.py`. Muestra cómo se anida una Persona. |
| [CL-7](#cl-7) | Esquemas de Artículo | Al escribir `schemas/item_schemas.py`. Aquí `Create` y `InDB` sí difieren bastante. |
| [CL-8](#cl-8) | Esquemas de Préstamo, entrega y devolución | Al escribir `schemas/loan_schemas.py`. No sigue el patrón estándar: el préstamo no se «actualiza», se entrega y se devuelve. |
| [CL-9](#cl-9) | Esquemas de Catálogo | Al escribir `schemas/catalog_schemas.py`. Un solo conjunto de esquemas sirve a los cuatro catálogos (DRY). |
| [SQ-1](#sq-1) | POST /loans en la Fase 1 | Mientras cableas router, service y repositorios de memoria. |
| [SQ-2](#sq-2) | Devolución parcial | Mientras programas `return_items`. |
| [SQ-3](#sq-3) | GET /loans con filtros y paginación | Al escribir `filters/` y `core/pagination.py` (Fase 2). |
| [SQ-4](#sq-4) | Camino de un error de dominio | Al probar una ruta con un caso que debe fallar. |
| [SQ-5](#sq-5) | Objetivo de la Fase 6: POST /loans transaccional | Como referencia de hacia dónde crece `create`. No lo implementes en la Fase 1. |
| [SQ-6](#sq-6) | Inicio de sesión con cookie (Fase 5) | Al llegar a la Fase 5. Decisión D-02: sesión en base de datos en vez de JWT. |
| [SQ-7](#sq-7) | Asistente de IA de solo lectura (Fase 12) | Como referencia del cierre del proyecto. El asistente solo lee y solo para administradores. |
| [SQ-8](#sq-8) | Entrega desde el frontend con conflicto (409) | Al programar la pantalla de nueva entrega (Fase 6 del frontend). |
| [ST-1](#st-1) | Estados de un préstamo | Al implementar `recalculate_status` y los filtros por estado. |

**Mapa rápido:** si vas a escribir un `router` mira FL-1 y SQ-1 · un `service` mira FL-2, FL-3 y CL-2 · un `schema` mira CL-4 y el de su entidad (CL-5 a CL-9) · un error mira CL-3 y SQ-4 · una tabla mira CL-1 · una pantalla de Angular mira FL-7 · si cambias la API mira FL-6.

---

## Diagramas de flujo

### FL-1 · Ciclo de una petición por capas

**Úsalo cuando:** Antes de escribir cualquier ruta: te recuerda qué hace cada capa y por dónde viaja un error.

```mermaid
flowchart TD
  C["Cliente HTTP"] --> MW["Middleware<br/>ID de correlación y tiempo"]
  MW --> R["Router<br/>valida con esquemas y filtros"]
  R -->|"422 si el cuerpo es inválido"| E422["Respuesta 422"]
  R --> DEP["Depends<br/>entrega service y operador"]
  DEP --> S["Service<br/>reglas de negocio"]
  S --> REPO["Repositorio<br/>contrato Protocol"]
  REPO --> M["Modelos del dominio"]
  S -->|"regla incumplida"| X["Error de dominio"]
  X --> H["Handler único<br/>traduce a 404, 409, 422"]
  H --> RESP["Respuesta JSON de error"]
  S -->|"éxito"| RS["Respuesta con response_model"]
  RS --> C
```

**Qué mirar:**
- El router **no** decide nada: solo valida entrada y delega.
- El service lanza errores de dominio; **un solo** handler (`core/error_handlers.py`) los convierte en HTTP.
- El service no sabe si el repositorio es de memoria o SQL: solo conoce el `Protocol`.

### FL-2 · Entrega de préstamo: validaciones antes de guardar

**Úsalo cuando:** Mientras programas `LoanService.create` (Fase 1, lección 4). Cada rombo es un `if` del service.

```mermaid
flowchart TD
  A(["POST /loans"]) --> B{"¿Cuerpo válido?<br/>al menos 1 artículo, sin repetidos"}
  B -->|"no"| E1["422"]
  B -->|"sí"| C{"¿Prestatario existe?"}
  C -->|"no"| E2["404 Prestatario"]
  C -->|"sí"| D{"¿Prestatario activo?<br/>RN-02"}
  D -->|"no"| E3["409 Prestatario inactivo"]
  D -->|"sí"| F{"¿Ubicación existe?"}
  F -->|"no"| E4["404 Ubicación"]
  F -->|"sí"| G{"¿Todos los artículos existen?"}
  G -->|"no"| E5["404 con los ids faltantes"]
  G -->|"sí"| H{"¿Todos aptos?<br/>RN-05 y RN-28"}
  H -->|"no"| E6["409 con los artículos afectados"]
  H -->|"sí"| I{"¿Alguno con entrega pendiente?<br/>RN-04"}
  I -->|"sí"| E6
  I -->|"no"| J["Construir Loan, LoanItems,<br/>loan_number y LoanEvent de checkout"]
  J --> K["Guardar todo junto<br/>RN-17"]
  K --> L(["201 con el préstamo"])
```

**Qué mirar:**
- **Todas** las validaciones van antes de cambiar nada: si algo falla, no queda un préstamo a medias.
- Junta todos los artículos con problema y devuélvelos en **un** error 409, no uno por uno.
- En la Fase 6 se agrega la transacción con bloqueo (ver SQ-5).

### FL-3 · Devolución total o parcial

**Úsalo cuando:** Mientras programas `LoanService.return_items`. Cubre el caso parcial y el cierre.

```mermaid
flowchart TD
  A(["POST /loans/id/returns"]) --> B{"¿Préstamo existe?"}
  B -->|"no"| E1["404"]
  B -->|"sí"| C{"¿Cada detalle pertenece<br/>a este préstamo? RN-06"}
  C -->|"no"| E2["422 o 409"]
  C -->|"sí"| D{"¿Alguno ya devuelto?<br/>RN-07"}
  D -->|"sí"| E3["409 ya devuelto"]
  D -->|"no"| F["Por cada detalle:<br/>registrar fecha, condición y observación"]
  F --> G{"¿Llegó dañado?<br/>RN-11"}
  G -->|"sí"| H["Artículo pasa a revisión"]
  G -->|"no"| I["Actualizar condición del artículo"]
  H --> J["Crear Servicio de devolución"]
  I --> J
  J --> K{"¿Quedan detalles pendientes?"}
  K -->|"sí"| L["Estado parcial<br/>RN-08"]
  K -->|"no"| M["Estado cerrado y fecha de cierre<br/>RN-09"]
  L --> N(["200 con el préstamo actualizado"])
  M --> N
```

**Qué mirar:**
- `checkout_condition` **nunca** se modifica (RN-30).
- La fecha de devolución no puede ser anterior a la de entrega (RN-16).
- El estado del préstamo se **recalcula** con los detalles; no se pasa desde el cliente.

### FL-4 · Orden para construir un módulo

**Úsalo cuando:** Cada vez que abras un módulo nuevo. Es el mismo orden para todos.

```mermaid
flowchart LR
  A["1. enums/módulo.py"] --> B["2. models/entidad.py"]
  B --> C["3. schemas/<br/>entidad_schemas.py"]
  C --> D["4. repositories/<br/>entidad_repository.py<br/>solo firmas"]
  D --> E["5. infrastructure/memory/<br/>módulo.py"]
  E --> F["6. services/<br/>entidad_service.py<br/>get, list, luego create"]
  F --> G["7. api/v1/routes/<br/>módulo.py"]
  G --> H["8. cablear en<br/>dependencies.py y v1/router.py"]
  H --> J["9. agregar a los contratos<br/>de lint-imports"]
  J --> I["10. probar en /docs y commit"]
```

**Qué mirar:**
- En el paso 6 empieza por lo más simple (`get`, `list`); deja `create` y las reglas para después.
- Si un paso te obliga a volver atrás a cambiar el anterior, revisa el diseño antes de seguir.

### FL-5 · Dependencias permitidas entre capas y módulos

**Úsalo cuando:** Cuando dudes si un `import` es válido.

```mermaid
flowchart TD
  subgraph CAPAS["Entre capas"]
    direction TB
    RT["api/v1/routes/"] --> SV["services/"]
    SV --> RP["repositories/<br/>Protocol"]
    RP --> MD["models/ y enums/"]
    SV --> MD
    RT --> SC["schemas/ y filters/"]
    SV --> SC
    INF["infrastructure/<br/>memory y sql"] --> MD
    DEP["api/dependencies.py"] --> INF
    DEP --> SV
  end
  subgraph MODS["Entre módulos"]
    direction TB
    PM["loans"] --> PR["borrowers"]
    PM --> AR["items"]
    PR --> CT["catalogs"]
    PR --> PE["people"]
    AR --> CT
  end
  CAPAS ~~~ MODS
```

**Qué mirar:**
- Una flecha significa «puede importar a».
- Ninguna capa de dominio (`enums/`, `models/`, `schemas/`, `filters/`, `repositories/`, `services/`) ni `api/v1/` importa de `app/infrastructure/`: las implementaciones cumplen el `Protocol` sin que el dominio las conozca, y solo `api/dependencies.py` las elige (ADR-0001).
- Prohibido: un service que importe FastAPI; un módulo de nivel bajo que importe uno de nivel alto, aunque estén en la misma carpeta (por ejemplo `services/item_service.py` importando `services/loan_service.py`). Lo comprueba `uv run lint-imports`.
- `loans` puede usar `items`, `borrowers` y `catalogs` a través de sus **contratos** o services.

### FL-6 · Contrato compartido entre backend y frontend

**Úsalo cuando:** Cada vez que cambias la API: te dice qué regenerar y en qué orden.

```mermaid
flowchart LR
  A["Cambio en backend<br/>schemas, rutas o errores"] --> B["uv run python<br/>scripts/export_openapi.py"]
  B --> C["contracts/openapi.json"]
  C --> D["npm run api:types<br/>en frontend/"]
  D --> E["src/app/api/schema.d.ts"]
  E --> F{"¿El frontend<br/>sigue compilando?"}
  F -->|"sí"| G["Commit: backend, contrato y tipos"]
  F -->|"no"| H["Ajustar *.api.ts y páginas<br/>y volver a compilar"]
  H --> F
```

**Qué mirar:**
- Si el backend cambia y el frontend deja de compilar, el error aparece en el build y no en el navegador del usuario.
- `schema.d.ts` se genera: nunca se edita a mano.

### FL-7 · Capas del frontend

**Úsalo cuando:** Al crear una pantalla nueva en Angular: qué archivo llama a cuál.

```mermaid
flowchart TD
  RT["app.routes.ts y feature.routes.ts<br/>rutas con carga diferida"] --> PG["pages/*.page.ts<br/>pantalla: señales y formularios"]
  GD["guardias<br/>auth.guard y role.guard"] -.-> RT
  PG --> CMP["components y shared/ui<br/>presentación sin HTTP"]
  PG --> API["feature.api.ts<br/>cliente HTTP"]
  PG --> FIL["feature.filters.ts"]
  API --> BASE["core/api<br/>api-base y pagination"]
  API --> TYP["feature.models.ts<br/>alias de schema.d.ts"]
  API --> INT["interceptores<br/>errores y credenciales"]
  INT --> BE["Backend /api/v1"]
  INT --> NOT["notifier<br/>avisos"]
```

**Qué mirar:**
- Las **reglas de negocio no están aquí**: viven en los services del backend.
- Las páginas no llaman a `HttpClient` directo: pasan por `*.api.ts`.
- Equivalencias con el backend: `*.api.ts` ≈ router visto desde el cliente; interceptores y guardias ≈ middleware y dependencias.

---

## Diagramas de clases

### CL-1 · Modelo de dominio

**Úsalo cuando:** Al escribir los modelos de `models/` en la Fase 1 y al diseñar las tablas de la Fase 3.

```mermaid
classDiagram
  class Person {
    +int id
    +str given_names
    +str first_surname
    +str second_surname
    +str institutional_email
    +full_name() str
  }
  class Borrower {
    +int id
    +int person_id
    +int program_id
    +BorrowerType type
    +str institutional_id
    +bool active
  }
  class Item {
    +int id
    +int item_type_id
    +int shelf_id
    +str name
    +str asset_tag
    +str serial_number
    +str barcode
    +str description
    +str image_key
    +OperationalStatus operational_status
    +ItemCondition current_condition
    +datetime registered_at
    +is_lendable() bool
  }
  class Loan {
    +int id
    +str loan_number
    +int borrower_id
    +int location_id
    +LoanStatus status
    +datetime loaned_at
    +datetime due_at
    +datetime closed_at
    +has_pending() bool
    +recalculate_status()
  }
  class LoanItem {
    +int id
    +int item_id
    +datetime checked_out_at
    +ItemCondition checkout_condition
    +datetime returned_at
    +ItemCondition return_condition
    +str return_notes
    +int return_event_id
    +is_pending() bool
    +register_return(condition, notes, returned_at)
  }
  class LoanEvent {
    +int id
    +int loan_id
    +int user_id
    +LoanEventType type
    +datetime occurred_at
  }
  class ItemType
  class Shelf
  class UsageLocation
  class AcademicProgram
  Person "1" <-- "0..1" Borrower : person_id
  AcademicProgram "0..1" <-- Borrower : program_id
  ItemType "1" <-- Item : item_type_id
  Shelf "1" <-- Item : shelf_id
  Borrower "1" <-- Loan : borrower_id
  UsageLocation "1" <-- Loan : location_id
  Loan "1" *-- "1..*" LoanItem
  Item "1" <-- LoanItem : item_id
  Loan "1" o-- "1..*" LoanEvent
```

**Qué mirar:**
- Los nombres de los campos son los de las columnas del ER (PT §7): por eso la Fase 4 solo cambia la clase base.
- `Item.name` viene de PT §14.3; falta en el ER de PT §7 (ver docs/Instruction.md §10).
- `User` (Fase 5) reutiliza `Person` igual que `Borrower`.

### CL-2 · Capas de un módulo con repositorio intercambiable

**Úsalo cuando:** Al decidir quién depende de quién. Es el diagrama más importante para evitar refactorizar.

```mermaid
classDiagram
  class ItemRouter {
    +list(filters, pagination)
    +get(id)
    +create(data)
    +update(id, data)
  }
  class ItemService {
    -repository ItemRepository
    -pending_checkouts PendingCheckoutReader
    -catalog_service CatalogService
    +list(filters, pagination)
    +get(id)
    +create(data)
    +update(id, data)
  }
  class ItemRepository {
    <<Protocol>>
    +get(id)
    +list(filters, pagination)
    +find_by_asset_tag(asset_tag)
    +add(item)
    +update(item)
  }
  class ItemMemoryRepository {
    -data dict
    -next_id int
  }
  class ItemSqlRepository {
    -session Session
  }
  class ItemCreate {
    <<schema>>
  }
  class ItemResponse {
    <<schema>>
  }
  class ItemFilters {
    <<filters>>
  }
  class Item {
    <<model>>
  }
  ItemRouter --> ItemService : Depends
  ItemRouter ..> ItemCreate : entrada
  ItemRouter ..> ItemResponse : salida
  ItemRouter ..> ItemFilters : query
  ItemService --> ItemRepository : usa el contrato
  ItemRepository <|.. ItemMemoryRepository : Fase 1
  ItemRepository <|.. ItemSqlRepository : Fase 4
  ItemRepository ..> Item
  ItemService ..> Item
```

**Qué mirar:**
- `ItemRepository` vive en `repositories/item_repository.py`; `ItemMemoryRepository` en `infrastructure/memory/items.py` e `ItemSqlRepository` en `infrastructure/sql/items.py` (ADR-0001).
- `dependencies.py` es el único lugar que decide si se entrega la implementación de memoria o la SQL.
- Las pruebas unitarias del service seguirán usando la de memoria después de la Fase 4.

### CL-3 · Jerarquía de errores de dominio

**Úsalo cuando:** Al escribir `core/exceptions.py` y al decidir qué error lanzar en un service.

```mermaid
classDiagram
  class DomainError {
    +str message
    +dict details
    error_code DOMAIN_ERROR
    http_status 400
  }
  class NotFoundError {
    +str resource
    +identifier
    error_code NOT_FOUND
    http_status 404
  }
  class ConflictError {
    error_code CONFLICT
    http_status 409
  }
  class BusinessRuleError {
    error_code BUSINESS_RULE
    http_status 422
  }
  class DuplicateError {
    +str field
    +value
    error_code DUPLICATE
  }
  DomainError <|-- NotFoundError
  DomainError <|-- ConflictError
  DomainError <|-- BusinessRuleError
  ConflictError <|-- DuplicateError
```

**Qué mirar:**
- Un solo handler (`core/error_handlers.py`) atrapa `DomainError` y usa su `http_status` y su `error_code`; no hace falta uno por clase.
- Sin `InUseError` (YAGNI): no hay DELETE, los catálogos se desactivan (RN-20). Una referencia nueva a una entrada inactiva es un `ConflictError`; las referencias que ya existían siguen siendo válidas.
- La Fase 5 agrega 401 y 403; la Fase 11 agrega 429.

### CL-4 · Patrón de esquemas por recurso (Base, Create, Update, InDB, Response)

**Úsalo cuando:** Al escribir cualquier archivo de `schemas/`. Evita mezclar entrada, salida y modelo.

```mermaid
classDiagram
  class ResourceBase {
    campos editables comunes
    con validación y límites
  }
  class ResourceCreate {
    hereda de Base
    agrega campos solo de alta
    extra forbid
  }
  class ResourceUpdate {
    mismos campos, todos opcionales
    se aplica con exclude_unset
  }
  class ResourceInDB {
    hereda de Base
    agrega id y campos de sistema
    uso interno, nunca sale por la API
  }
  class ResourceResponse {
    lo que ve el cliente
    id, campos públicos y calculados
  }
  class ResourcePage {
    items
    total
    skip
    limit
  }
  ResourceBase <|-- ResourceCreate
  ResourceBase <|-- ResourceInDB
  ResourceInDB <|-- ResourceResponse
  ResourceUpdate ..> ResourceBase : mismos nombres
  ResourcePage o-- ResourceResponse
```

**Qué mirar:**
- Son los cuatro modelos del workbook (Semana 6): **Create, Update, InDB y Response**, más la `Base` que evita repetir campos (DRY).
- `Update` no hereda de `Base` porque todos sus campos son opcionales; conserva los mismos nombres.
- `InDB` es lo que el service maneja internamente; `Response` decide qué parte se muestra y agrega campos calculados.
- Ningún esquema de entrada acepta `id`, `operational_status` ni fechas de sistema.

### CL-5 · Esquemas de Persona

**Úsalo cuando:** Al escribir `schemas/person_schemas.py`. Es el esquema más simple: úsalo de ejemplo para los demás.

```mermaid
classDiagram
  class PersonBase {
    +str given_names hasta 60
    +str first_surname hasta 60
    +str second_surname hasta 60 opcional
    +str institutional_email hasta 254 opcional
  }
  class PersonCreate
  class PersonUpdate {
    +str given_names hasta 60 opcional
    +str first_surname hasta 60 opcional
    +str second_surname hasta 60 opcional
    +str institutional_email hasta 254 opcional
  }
  class PersonInDB {
    +int id
  }
  class PersonResponse {
    +str full_name calculado
  }
  PersonBase <|-- PersonCreate
  PersonBase <|-- PersonInDB
  PersonInDB <|-- PersonResponse
```

**Qué mirar:**
- `PersonCreate` no agrega nada: es igual a `Base`, pero existe para que la ruta tenga su propio nombre y poder crecer sin romper otros usos.
- Se reutiliza dentro de `BorrowerCreate` y `BorrowerResponse` (anidada).

### CL-6 · Esquemas de Prestatario

**Úsalo cuando:** Al escribir `schemas/borrower_schemas.py`. Muestra cómo se anida una Persona.

```mermaid
classDiagram
  class BorrowerBase {
    +BorrowerType type
    +str institutional_id hasta 20
    +int program_id opcional
  }
  class BorrowerCreate {
    +PersonCreate person
  }
  class BorrowerUpdate {
    +BorrowerType type opcional
    +str institutional_id hasta 20 opcional
    +int program_id opcional
    +bool active opcional
    +PersonUpdate person opcional
  }
  class BorrowerInDB {
    +int id
    +int person_id
    +bool active
  }
  class BorrowerResponse {
    +PersonResponse person
  }
  class BorrowerPage {
    +list items
    +int total
    +int skip
    +int limit
  }
  BorrowerBase <|-- BorrowerCreate
  BorrowerBase <|-- BorrowerInDB
  BorrowerInDB <|-- BorrowerResponse
  BorrowerPage o-- BorrowerResponse
  BorrowerCreate ..> PersonCreate : anida
  BorrowerResponse ..> PersonResponse : anida
  BorrowerUpdate ..> PersonUpdate : anida
```

**Qué mirar:**
- `active` **no** está en `Create` (nace activo) pero sí en `Update`: así se desactiva (RN-20).
- La matrícula es texto, nunca número (PT §7.1).
- Los límites de personas (60 y 254) y de la matrícula (20, solo letras, dígitos y guiones) se fijaron en la Fase 1; PT §14.3 solo da los de artículo.
- El service crea primero la `Person` y luego el `Borrower` con su `person_id`.

### CL-7 · Esquemas de Artículo

**Úsalo cuando:** Al escribir `schemas/item_schemas.py`. Aquí `Create` y `InDB` sí difieren bastante.

```mermaid
classDiagram
  class ItemBase {
    +str name hasta 90
    +str asset_tag hasta 30
    +str serial_number hasta 50 opcional
    +str barcode hasta 50
    +str description hasta 500
    +int item_type_id
    +int shelf_id
  }
  class ItemCreate {
    +ItemCondition current_condition
  }
  class ItemUpdate {
    +str name opcional
    +str asset_tag opcional
    +str serial_number opcional
    +str barcode opcional
    +str description opcional
    +int item_type_id opcional
    +int shelf_id opcional
    +ItemCondition current_condition opcional
    sin operational_status
  }
  class ItemInDB {
    +int id
    +OperationalStatus operational_status
    +ItemCondition current_condition
    +str image_key opcional
    +datetime registered_at
  }
  class ItemResponse {
    +bool available calculado
  }
  class ItemPage {
    +list items
    +int total
    +int skip
    +int limit
  }
  ItemBase <|-- ItemCreate
  ItemBase <|-- ItemInDB
  ItemInDB <|-- ItemResponse
  ItemPage o-- ItemResponse
```

**Qué mirar:**
- `operational_status` lo fija el servidor al crear (activo, o en revisión si llega dañado, RN-28); la baja es otro flujo (Fase 6), por eso `Update` no lo tiene.
- `available` se calcula con estado, condición y entregas pendientes (PT §5.1).
- Los límites de longitud salen de PT §14.3.

### CL-8 · Esquemas de Préstamo, entrega y devolución

**Úsalo cuando:** Al escribir `schemas/loan_schemas.py`. No sigue el patrón estándar: el préstamo no se «actualiza», se entrega y se devuelve.

```mermaid
classDiagram
  class LoanItemCreate {
    +int item_id
    +ItemCondition checkout_condition
  }
  class LoanCreate {
    +int borrower_id
    +int location_id
    +datetime due_at opcional
    +list items
  }
  class ReturnItemCreate {
    +int loan_item_id
    +ItemCondition return_condition
    +str return_notes opcional
  }
  class ReturnCreate {
    +list items
  }
  class LoanBase {
    +int borrower_id
    +int location_id
    +datetime due_at opcional
  }
  class LoanInDB {
    +int id
    +str loan_number
    +LoanStatus status
    +datetime loaned_at
    +datetime closed_at opcional
  }
  class LoanItemResponse {
    +int id
    +int item_id
    +datetime checked_out_at
    +ItemCondition checkout_condition
    +datetime returned_at opcional
    +ItemCondition return_condition opcional
    +str return_notes opcional
    +bool pending calculado
  }
  class LoanResponse {
    +list items
    +int pending_count calculado
    +bool is_overdue calculado
  }
  class LoanPage {
    +list items
    +int total
    +int skip
    +int limit
  }
  LoanBase <|-- LoanCreate
  LoanBase <|-- LoanInDB
  LoanInDB <|-- LoanResponse
  LoanCreate o-- LoanItemCreate
  ReturnCreate o-- ReturnItemCreate
  LoanResponse o-- LoanItemResponse
  LoanPage o-- LoanResponse
```

**Qué mirar:**
- **No hay `LoanUpdate`:** no existe un PATCH de préstamos. Los cambios son la devolución (`ReturnCreate`) y, en fases posteriores, acciones propias.
- No hay campo de observaciones de entrega (PT §14.1). Folio, fecha efectiva y operador los decide el servidor.
- `LoanCreate` exige al menos un artículo y sin repetidos (RN-03).
- `is_overdue` y `pending_count` son calculados; «vencido» no es un estado (ver ST-1).

### CL-9 · Esquemas de Catálogo

**Úsalo cuando:** Al escribir `schemas/catalog_schemas.py`. Un solo conjunto de esquemas sirve a los cuatro catálogos (DRY).

```mermaid
classDiagram
  class CatalogType {
    <<enum>>
    item-types
    shelves
    locations
    programs
  }
  class CatalogBase {
    +str texto principal
    +str description opcional
  }
  class CatalogCreate
  class CatalogUpdate {
    +str texto principal opcional
    +str description opcional
    +bool active opcional
  }
  class CatalogInDB {
    +int id
    +bool active
  }
  class CatalogResponse
  CatalogBase <|-- CatalogCreate
  CatalogBase <|-- CatalogInDB
  CatalogInDB <|-- CatalogResponse
  CatalogType ..> CatalogResponse : elige el catálogo en la ruta
```

**Qué mirar:**
- En la Fase 1 solo se usa `CatalogResponse` (los catálogos son de lectura); `Create` y `Update` llegan en la Fase 2.
- El «texto principal» es `name` en tipos y programas, `code` en anaqueles y `building` en ubicaciones; decide en la Fase 1 si lo normalizas a `name` en la respuesta.

---

## Diagramas de secuencia

### SQ-1 · POST /loans en la Fase 1

**Úsalo cuando:** Mientras cableas router, service y repositorios de memoria.

```mermaid
sequenceDiagram
  actor Op as Operador
  participant R as LoanRouter
  participant DP as dependencies
  participant S as LoanService
  participant PR as BorrowerRepository
  participant AR as ItemRepository
  participant PM as LoanRepository
  Op->>R: POST /loans con cuerpo JSON
  R->>R: Pydantic valida LoanCreate
  R->>DP: Depends get_current_operator y service
  DP-->>R: operador demo y service
  R->>S: create(data, operator_id)
  S->>PR: get(borrower_id)
  PR-->>S: Borrower o None
  S->>AR: get_many(ids)
  AR-->>S: lista de Item
  S->>PM: items_with_pending_checkout(ids)
  PM-->>S: ids ocupados
  alt alguna validación falla
    S-->>R: lanza NotFoundError o ConflictError
    R-->>Op: 404 o 409 (lo arma el handler)
  else todo válido
    S->>S: construye Loan, LoanItems, loan_number y LoanEvent
    S->>PM: save(loan)
    PM-->>S: loan con id
    S-->>R: Loan
    R-->>Op: 201 LoanResponse
  end
```

**Qué mirar:**
- Compara con FL-2: cada `alt` de aquí es un rombo de allá.
- El operador viene de `Depends(get_current_operator)`; en la Fase 5 solo cambia ese proveedor.

### SQ-2 · Devolución parcial

**Úsalo cuando:** Mientras programas `return_items`.

```mermaid
sequenceDiagram
  actor Op as Operador
  participant R as LoanRouter
  participant S as LoanService
  participant PM as LoanRepository
  participant AR as ItemRepository
  Op->>R: POST /loans/12/returns
  R->>S: return_items(12, data, operator_id)
  S->>PM: get_with_items(12)
  PM-->>S: Loan con sus LoanItems
  S->>S: verifica pertenencia y que estén pendientes
  loop por cada detalle devuelto
    S->>S: loan_item.register_return(condition, notes, utc_now())
    S->>AR: get(item_id)
    AR-->>S: Item
    S->>S: actualiza condición y estado si llegó dañado
    S->>AR: update(item)
  end
  S->>S: crea LoanEvent de devolución
  S->>S: loan.recalculate_status()
  S->>PM: save(loan)
  S-->>R: Loan
  R-->>Op: 200 LoanResponse con estado parcial o cerrado
```

**Qué mirar:**
- En la Fase 6 los cambios de artículos y préstamo van en **una sola transacción**.

### SQ-3 · GET /loans con filtros y paginación

**Úsalo cuando:** Al escribir `filters/` y `core/pagination.py` (Fase 2).

```mermaid
sequenceDiagram
  actor Cl as Cliente
  participant R as LoanRouter
  participant S as LoanService
  participant PM as LoanRepository
  Cl->>R: GET /loans?status=active&skip=0&limit=20
  R->>R: construye LoanFilters y PaginationParams con Depends
  R->>S: list(filters, pagination)
  S->>PM: list(filters, pagination)
  PM->>PM: filtra y cuenta el total ANTES de paginar
  PM-->>S: items y total
  S-->>R: items y total
  R-->>Cl: 200 LoanPage con items, total, skip y limit
```

**Qué mirar:**
- El total se cuenta con los filtros aplicados, pero **antes** de recortar la página.
- El intervalo de fechas incluye el inicio y excluye el fin.

### SQ-4 · Camino de un error de dominio

**Úsalo cuando:** Al probar una ruta con un caso que debe fallar.

```mermaid
sequenceDiagram
  actor Cl as Cliente
  participant MW as Middleware
  participant R as Router
  participant S as Service
  participant H as Handler de errores
  Cl->>MW: petición
  MW->>MW: asigna X-Request-ID
  MW->>R: continúa
  R->>S: llama al service
  S-->>R: lanza ConflictError
  R-->>H: la excepción sube sin atraparse
  H->>H: toma estado y código de la excepción
  H-->>MW: JSON con detail, error_code, status_code y correlation_id
  MW-->>Cl: 409 con X-Request-ID y X-Process-Time
```

**Qué mirar:**
- Ni el router ni el service hacen `try/except` para armar respuestas HTTP.

### SQ-5 · Objetivo de la Fase 6: POST /loans transaccional

**Úsalo cuando:** Como referencia de hacia dónde crece `create`. No lo implementes en la Fase 1.

```mermaid
sequenceDiagram
  actor Op as Operador
  participant R as Router
  participant AU as Sesión y roles
  participant S as LoanService
  participant UW as Unidad de trabajo
  participant DB as MySQL
  Op->>R: POST /loans con Idempotency-Key
  R->>AU: valida cookie de sesión y rol
  AU-->>R: operador
  R->>S: create(data, operator_id, idempotency_key)
  S->>UW: abrir transacción
  UW->>DB: busca clave de idempotencia
  alt clave ya usada
    DB-->>S: resultado guardado
    S-->>R: mismo resultado
  else clave nueva
    S->>DB: SELECT FOR UPDATE de los artículos, orden por id
    DB-->>S: filas bloqueadas
    S->>S: valida aptitud y entregas pendientes
    alt hay conflicto
      S->>UW: rollback
      S-->>R: ConflictError
      R-->>Op: 409
    else todo válido
      S->>DB: inserta préstamo, detalles y servicio
      S->>DB: inserta registro de auditoría
      S->>UW: commit
      S-->>R: Loan
      R-->>Op: 201
    end
  end
```

**Qué mirar:**
- Ordenar los bloqueos por id evita interbloqueos entre dos entregas simultáneas.
- Ver PT §7.2 (bloqueo) y las pruebas de concurrencia de la Fase 7.

### SQ-6 · Inicio de sesión con cookie (Fase 5)

**Úsalo cuando:** Al llegar a la Fase 5. Decisión D-02: sesión en base de datos en vez de JWT.

```mermaid
sequenceDiagram
  actor U as Usuario
  participant R as AuthRouter
  participant S as AuthService
  participant UR as UserRepository
  participant SR as SessionRepository
  U->>R: POST /auth/login con correo y contraseña
  R->>S: log_in(email, password)
  S->>UR: find_by_email(email)
  UR-->>S: User o None
  alt no existe, inactivo o contraseña incorrecta
    S-->>R: AuthenticationError (mensaje genérico)
    R-->>U: 401
  else válido
    S->>SR: create(user_id, expires_at)
    SR-->>S: sesión con token
    S-->>R: token
    R-->>U: 200 con cookie HttpOnly y SameSite
  end
```

**Qué mirar:**
- El mensaje de error es el mismo para usuario inexistente y contraseña incorrecta.
- Desactivar un usuario borra sus sesiones: con JWT sin almacén eso no se podría.

### SQ-7 · Asistente de IA de solo lectura (Fase 12)

**Úsalo cuando:** Como referencia del cierre del proyecto. El asistente solo lee y solo para administradores.

```mermaid
sequenceDiagram
  actor A as Administrador
  participant R as AssistantRouter
  participant S as AssistantService
  participant LL as Modelo de IA
  participant T as Herramientas cerradas
  participant Q as Servicios de consulta
  A->>R: POST /assistant/messages
  R->>R: exige rol administrador
  R->>S: respond(message, admin)
  loop hasta límite de pasos
    S->>LL: mensaje y lista de las 7 herramientas
    LL-->>S: pide una herramienta con argumentos
    S->>S: valida nombre y argumentos contra la lista cerrada
    S->>T: ejecuta herramienta
    T->>Q: llama al service de consulta (solo lectura)
    Q-->>T: datos con límite de filas
    T-->>S: resultado
  end
  S->>LL: resultados de las herramientas
  LL-->>S: respuesta en lenguaje natural
  S-->>R: respuesta
  R-->>A: 200
```

**Qué mirar:**
- El modelo **no** escribe SQL ni llama a servicios de escritura.
- Si pide una herramienta fuera de la lista, se rechaza y se registra.

### SQ-8 · Entrega desde el frontend con conflicto (409)

**Úsalo cuando:** Al programar la pantalla de nueva entrega (Fase 6 del frontend).

```mermaid
sequenceDiagram
  actor Op as Operador
  participant P as new-loan.page
  participant A as loans.api
  participant I as error.interceptor
  participant B as Backend
  Op->>P: confirma la entrega
  P->>P: deshabilita el botón y genera la clave de idempotencia
  P->>A: create(draft, idempotencyKey)
  A->>B: POST /api/v1/loans con Idempotency-Key
  alt todo disponible
    B-->>A: 201 con el préstamo
    A-->>P: LoanResponse
    P-->>Op: aviso de éxito y navega al detalle
  else artículos no disponibles
    B-->>I: 409 con detail, error_code y artículos afectados
    I-->>A: AppError
    A-->>P: AppError
    P->>P: conserva el borrador, marca los artículos en conflicto
    P-->>Op: lista de artículos y motivo, botón habilitado
  end
```

**Qué mirar:**
- Si el operador pulsa dos veces o la red reintenta, la misma clave evita crear dos préstamos.
- El borrador no se pierde ante un 409: solo se piden cambios en los artículos afectados.

---

## Diagrama de estados

### ST-1 · Estados de un préstamo

**Úsalo cuando:** Al implementar `recalculate_status` y los filtros por estado.

```mermaid
stateDiagram-v2
  [*] --> active : entrega registrada
  active --> partial : se devuelve parte de los artículos
  partial --> partial : otra devolución parcial
  active --> closed : se devuelven todos de una vez
  partial --> closed : se devuelve el último pendiente
  closed --> [*]
```

**Qué mirar:**
- El estado **se calcula** a partir de los detalles; nunca lo envía el cliente.
- «Vencido» no es un estado: es un campo calculado (fecha límite pasada y con pendientes).
