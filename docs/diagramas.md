# Diagramas · Campus Item Manager

> Versión 1.0 · 12 de diciembre de 2026. Para consultar mientras programas. Cada diagrama tiene un ID (por ejemplo **FL-2**) que las plantillas y el cronograma citan.
> Los diagramas están en Mermaid: se ven en GitHub, GitLab, VS Code (extensión Markdown Preview Mermaid) y Obsidian. La versión `diagramas.html` los trae ya dibujados.

## Índice

| ID | Diagrama | Úsalo cuando |
|---|---|---|
| [FL-1](#fl-1) | Ciclo de una petición por capas | Antes de escribir cualquier ruta: te recuerda qué hace cada capa y por dónde viaja un error. |
| [FL-2](#fl-2) | Entrega de préstamo: validaciones antes de guardar | Mientras programas `PrestamoService.crear` (Fase 1, lección 4). Cada rombo es un `if` del service. |
| [FL-3](#fl-3) | Devolución total o parcial | Mientras programas `PrestamoService.devolver`. Cubre el caso parcial y el cierre. |
| [FL-4](#fl-4) | Orden para construir un módulo | Cada vez que abras un módulo nuevo. Es el mismo orden para todos. |
| [FL-5](#fl-5) | Dependencias permitidas entre capas y módulos | Cuando dudes si un `import` es válido. |
| [FL-6](#fl-6) | Contrato compartido entre backend y frontend | Cada vez que cambias la API: te dice qué regenerar y en qué orden. |
| [FL-7](#fl-7) | Capas del frontend | Al crear una pantalla nueva en Angular: qué archivo llama a cuál. |
| [CL-1](#cl-1) | Modelo de dominio | Al escribir los `models.py` de la Fase 1 y al diseñar las tablas de la Fase 3. |
| [CL-2](#cl-2) | Capas de un módulo con repositorio intercambiable | Al decidir quién depende de quién. Es el diagrama más importante para evitar refactorizar. |
| [CL-3](#cl-3) | Jerarquía de errores de dominio | Al escribir `core/exceptions.py` y al decidir qué error lanzar en un service. |
| [CL-4](#cl-4) | Patrón de esquemas por recurso (Base, Crear, Actualizar, InDB, Respuesta) | Al escribir cualquier `schemas.py`. Evita mezclar entrada, salida y modelo. |
| [CL-5](#cl-5) | Esquemas de Persona | Al escribir `personas/schemas.py`. Es el esquema más simple: úsalo de ejemplo para los demás. |
| [CL-6](#cl-6) | Esquemas de Prestatario | Al escribir `prestatarios/schemas.py`. Muestra cómo se anida una Persona. |
| [CL-7](#cl-7) | Esquemas de Artículo | Al escribir `articulos/schemas.py`. Aquí `Crear` y `InDB` sí difieren bastante. |
| [CL-8](#cl-8) | Esquemas de Préstamo, entrega y devolución | Al escribir `prestamos/schemas.py`. No sigue el patrón estándar: el préstamo no se «actualiza», se entrega y se devuelve. |
| [CL-9](#cl-9) | Esquemas de Catálogo | Al escribir `catalogos/schemas.py`. Un solo conjunto de esquemas sirve a los cuatro catálogos (DRY). |
| [SQ-1](#sq-1) | POST /prestamos en la Fase 1 | Mientras cableas router, service y repositorios de memoria. |
| [SQ-2](#sq-2) | Devolución parcial | Mientras programas `devolver`. |
| [SQ-3](#sq-3) | GET /prestamos con filtros y paginación | Al escribir `filtros.py` y `core/paginacion.py` (Fase 2). |
| [SQ-4](#sq-4) | Camino de un error de dominio | Al probar una ruta con un caso que debe fallar. |
| [SQ-5](#sq-5) | Objetivo de la Fase 6: POST /prestamos transaccional | Como referencia de hacia dónde crece `crear`. No lo implementes en la Fase 1. |
| [SQ-6](#sq-6) | Inicio de sesión con cookie (Fase 5) | Al llegar a la Fase 5. Decisión D-02: sesión en base de datos en vez de JWT. |
| [SQ-7](#sq-7) | Asistente de IA de solo lectura (Fase 12) | Como referencia del cierre del proyecto. El asistente solo lee y solo para administradores. |
| [SQ-8](#sq-8) | Entrega desde el frontend con conflicto (409) | Al programar la pantalla de nueva entrega (Fase 6 del frontend). |
| [ST-1](#st-1) | Estados de un préstamo | Al implementar `recalcular_estado` y los filtros por estado. |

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

**Úsalo cuando:** Mientras programas `PrestamoService.crear` (Fase 1, lección 4). Cada rombo es un `if` del service.

```mermaid
flowchart TD
  A(["POST /prestamos"]) --> B{"¿Cuerpo válido?<br/>al menos 1 artículo, sin repetidos"}
  B -->|"no"| E1["422"]
  B -->|"sí"| C{"¿Prestatario existe?"}
  C -->|"no"| E2["404 Prestatario"]
  C -->|"sí"| D{"¿Prestatario activo?<br/>RN-02"}
  D -->|"no"| E3["409 o 422 según decisión"]
  D -->|"sí"| F{"¿Ubicación existe?"}
  F -->|"no"| E4["404 Ubicación"]
  F -->|"sí"| G{"¿Todos los artículos existen?"}
  G -->|"no"| E5["404 con los ids faltantes"]
  G -->|"sí"| H{"¿Todos aptos?<br/>RN-05 y RN-28"}
  H -->|"no"| E6["409 con los artículos afectados"]
  H -->|"sí"| I{"¿Alguno con entrega pendiente?<br/>RN-04"}
  I -->|"sí"| E6
  I -->|"no"| J["Construir Prestamo, detalles,<br/>folio y Servicio de entrega"]
  J --> K["Guardar todo junto<br/>RN-17"]
  K --> L(["201 con el préstamo"])
```

**Qué mirar:**
- **Todas** las validaciones van antes de cambiar nada: si algo falla, no queda un préstamo a medias.
- Junta todos los artículos con problema y devuélvelos en **un** error 409, no uno por uno.
- En la Fase 6 se agrega la transacción con bloqueo (ver SQ-5).

### FL-3 · Devolución total o parcial

**Úsalo cuando:** Mientras programas `PrestamoService.devolver`. Cubre el caso parcial y el cierre.

```mermaid
flowchart TD
  A(["POST /prestamos/id/devoluciones"]) --> B{"¿Préstamo existe?"}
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
- `condicion_entrega` **nunca** se modifica (RN-30).
- La fecha de devolución no puede ser anterior a la de entrega (RN-16).
- El estado del préstamo se **recalcula** con los detalles; no se pasa desde el cliente.

### FL-4 · Orden para construir un módulo

**Úsalo cuando:** Cada vez que abras un módulo nuevo. Es el mismo orden para todos.

```mermaid
flowchart LR
  A["1. enums.py"] --> B["2. models.py"]
  B --> C["3. schemas.py"]
  C --> D["4. repository.py<br/>solo firmas"]
  D --> E["5. repository_memoria.py"]
  E --> F["6. service.py<br/>obtener, listar, luego crear"]
  F --> G["7. router.py"]
  G --> H["8. cablear en<br/>dependencies.py y v1/router.py"]
  H --> I["9. probar en /docs y commit"]
```

**Qué mirar:**
- En el paso 6 empieza por lo más simple (`obtener`, `listar`); deja `crear` y las reglas para después.
- Si un paso te obliga a volver atrás a cambiar el anterior, revisa el diseño antes de seguir.

### FL-5 · Dependencias permitidas entre capas y módulos

**Úsalo cuando:** Cuando dudes si un `import` es válido.

```mermaid
flowchart TD
  subgraph CAPAS["Dentro de un módulo"]
    direction TB
    RT["router.py"] --> SV["service.py"]
    SV --> RP["repository.py<br/>Protocol"]
    RP --> MD["models.py y enums.py"]
    SV --> MD
    RT --> SC["schemas.py y filtros.py"]
    SV --> SC
  end
  subgraph MODS["Entre módulos"]
    direction TB
    CT["catalogos"] --> PR["prestatarios"]
    PE["personas"] --> PR
    CT --> AR["articulos"]
    PR --> PM["prestamos"]
    AR --> PM
  end
  CAPAS ~~~ MODS
```

**Qué mirar:**
- Una flecha significa «puede importar a».
- Prohibido: un `service.py` que importe FastAPI; un módulo de nivel bajo que importe uno de nivel alto (por ejemplo `articulos` importando `prestamos`).
- `prestamos` puede usar `articulos`, `prestatarios` y `catalogos` a través de sus **contratos** o services.

### FL-6 · Contrato compartido entre backend y frontend

**Úsalo cuando:** Cada vez que cambias la API: te dice qué regenerar y en qué orden.

```mermaid
flowchart LR
  A["Cambio en backend<br/>schemas, rutas o errores"] --> B["uv run python<br/>scripts/exportar_openapi.py"]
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
  PG --> FIL["feature.filtros.ts"]
  API --> BASE["core/api<br/>api-base y paginacion"]
  API --> TYP["feature.models.ts<br/>alias de schema.d.ts"]
  API --> INT["interceptores<br/>errores y credenciales"]
  INT --> BE["Backend /api/v1"]
  INT --> NOT["notificador<br/>avisos"]
```

**Qué mirar:**
- Las **reglas de negocio no están aquí**: viven en los services del backend.
- Las páginas no llaman a `HttpClient` directo: pasan por `*.api.ts`.
- Equivalencias con el backend: `*.api.ts` ≈ router visto desde el cliente; interceptores y guardias ≈ middleware y dependencias.

---

## Diagramas de clases

### CL-1 · Modelo de dominio

**Úsalo cuando:** Al escribir los `models.py` de la Fase 1 y al diseñar las tablas de la Fase 3.

```mermaid
classDiagram
  class Persona {
    +int id
    +str nombres
    +str primer_apellido
    +str segundo_apellido
    +str correo_institucional
    +nombre_completo() str
  }
  class Prestatario {
    +int id
    +int persona_id
    +int programa_id
    +TipoPrestatario tipo
    +str matricula
    +bool activo
  }
  class Articulo {
    +int id
    +int tipo_id
    +int anaquel_id
    +str nombre
    +str etiqueta
    +str numero_serie
    +str codigo_barras
    +str descripcion
    +str imagen_clave
    +EstadoOperativo estado_operativo
    +CondicionArticulo condicion_actual
    +datetime fecha_alta
    +es_apto_para_prestar() bool
  }
  class Prestamo {
    +int id
    +str folio
    +int prestatario_id
    +int ubicacion_id
    +EstadoPrestamo estado
    +datetime fecha_prestamo
    +datetime fecha_limite
    +datetime fecha_cierre
    +tiene_pendientes() bool
    +recalcular_estado()
  }
  class DetallePrestamo {
    +int id
    +int articulo_id
    +datetime fecha_entrega
    +CondicionArticulo condicion_entrega
    +datetime fecha_devolucion
    +CondicionArticulo condicion_devolucion
    +str observacion_devolucion
    +esta_pendiente() bool
    +registrar_devolucion(condicion, observacion, fecha)
  }
  class Servicio {
    +int id
    +int usuario_id
    +TipoServicio tipo
    +datetime fecha
  }
  class TipoArticulo
  class Anaquel
  class UbicacionUso
  class ProgramaEducativo
  Persona "1" <-- "0..1" Prestatario : persona_id
  ProgramaEducativo "0..1" <-- Prestatario : programa_id
  TipoArticulo "1" <-- Articulo : tipo_id
  Anaquel "1" <-- Articulo : anaquel_id
  Prestatario "1" <-- Prestamo : prestatario_id
  UbicacionUso "1" <-- Prestamo : ubicacion_id
  Prestamo "1" *-- "1..*" DetallePrestamo
  Articulo "1" <-- DetallePrestamo : articulo_id
  Prestamo "1" o-- "1..*" Servicio
```

**Qué mirar:**
- Los nombres de los campos son los de las columnas del ER (PT §7): por eso la Fase 4 solo cambia la clase base.
- `Articulo.nombre` viene de PT §14.3; falta en el ER de PT §7 (ver docs/Instruction.md §10).
- `Usuario` (Fase 5) reutiliza `Persona` igual que `Prestatario`.

### CL-2 · Capas de un módulo con repositorio intercambiable

**Úsalo cuando:** Al decidir quién depende de quién. Es el diagrama más importante para evitar refactorizar.

```mermaid
classDiagram
  class ArticuloRouter {
    +listar(filtros, paginacion)
    +obtener(id)
    +crear(datos)
    +actualizar(id, datos)
  }
  class ArticuloService {
    -repo ArticuloRepositorio
    -catalogos CatalogoRepositorio
    +listar(filtros, paginacion)
    +obtener(id)
    +crear(datos)
    +actualizar(id, datos)
  }
  class ArticuloRepositorio {
    <<Protocol>>
    +obtener(id)
    +listar(filtros, paginacion)
    +buscar_por_etiqueta(etiqueta)
    +agregar(articulo)
    +actualizar(articulo)
  }
  class ArticuloRepositorioMemoria {
    -datos dict
    -siguiente_id int
  }
  class ArticuloRepositorioSql {
    -sesion Session
  }
  class ArticuloCrear {
    <<schema>>
  }
  class ArticuloRespuesta {
    <<schema>>
  }
  class ArticuloFiltros {
    <<filtros>>
  }
  class Articulo {
    <<modelo>>
  }
  ArticuloRouter --> ArticuloService : Depends
  ArticuloRouter ..> ArticuloCrear : entrada
  ArticuloRouter ..> ArticuloRespuesta : salida
  ArticuloRouter ..> ArticuloFiltros : query
  ArticuloService --> ArticuloRepositorio : usa el contrato
  ArticuloRepositorio <|.. ArticuloRepositorioMemoria : Fase 1
  ArticuloRepositorio <|.. ArticuloRepositorioSql : Fase 4
  ArticuloRepositorio ..> Articulo
  ArticuloService ..> Articulo
```

**Qué mirar:**
- `dependencies.py` es el único lugar que decide si se entrega la implementación de memoria o la SQL.
- Las pruebas unitarias del service seguirán usando la de memoria después de la Fase 4.

### CL-3 · Jerarquía de errores de dominio

**Úsalo cuando:** Al escribir `core/exceptions.py` y al decidir qué error lanzar en un service.

```mermaid
classDiagram
  class ErrorDeDominio {
    +str mensaje
    +str codigo_error
    +int estado_http
  }
  class NoEncontradoError {
    +str recurso
    +identificador
    estado 404
  }
  class ConflictoError {
    estado 409
  }
  class ReglaDeNegocioError {
    estado 422
  }
  class DuplicadoError
  class EnUsoError
  ErrorDeDominio <|-- NoEncontradoError
  ErrorDeDominio <|-- ConflictoError
  ErrorDeDominio <|-- ReglaDeNegocioError
  ConflictoError <|-- DuplicadoError
  ConflictoError <|-- EnUsoError
```

**Qué mirar:**
- Un solo handler atrapa `ErrorDeDominio` y usa su estado; no hace falta uno por clase.
- La Fase 5 agrega 401 y 403; la Fase 11 agrega 429.

### CL-4 · Patrón de esquemas por recurso (Base, Crear, Actualizar, InDB, Respuesta)

**Úsalo cuando:** Al escribir cualquier `schemas.py`. Evita mezclar entrada, salida y modelo.

```mermaid
classDiagram
  class RecursoBase {
    campos editables comunes
    con validación y límites
  }
  class RecursoCrear {
    hereda de Base
    agrega campos solo de alta
    extra forbid
  }
  class RecursoActualizar {
    mismos campos, todos opcionales
    se aplica con exclude_unset
  }
  class RecursoInDB {
    hereda de Base
    agrega id y campos de sistema
    uso interno, nunca sale por la API
  }
  class RecursoRespuesta {
    lo que ve el cliente
    id, campos públicos y calculados
  }
  class RecursoPagina {
    items
    total
    skip
    limit
  }
  RecursoBase <|-- RecursoCrear
  RecursoBase <|-- RecursoInDB
  RecursoInDB <|-- RecursoRespuesta
  RecursoActualizar ..> RecursoBase : mismos nombres
  RecursoPagina o-- RecursoRespuesta
```

**Qué mirar:**
- Son los cuatro modelos del workbook (Semana 6): **Create, Update, InDB y Response**, más la `Base` que evita repetir campos (DRY).
- `Actualizar` no hereda de `Base` porque todos sus campos son opcionales; conserva los mismos nombres.
- `InDB` es lo que el service maneja internamente; `Respuesta` decide qué parte se muestra y agrega campos calculados.
- Ningún esquema de entrada acepta `id`, `estado_operativo` ni fechas de sistema.

### CL-5 · Esquemas de Persona

**Úsalo cuando:** Al escribir `personas/schemas.py`. Es el esquema más simple: úsalo de ejemplo para los demás.

```mermaid
classDiagram
  class PersonaBase {
    +str nombres
    +str primer_apellido
    +str segundo_apellido opcional
    +str correo_institucional opcional
  }
  class PersonaCrear
  class PersonaActualizar {
    +str nombres opcional
    +str primer_apellido opcional
    +str segundo_apellido opcional
    +str correo_institucional opcional
  }
  class PersonaInDB {
    +int id
  }
  class PersonaRespuesta {
    +str nombre_completo calculado
  }
  PersonaBase <|-- PersonaCrear
  PersonaBase <|-- PersonaInDB
  PersonaInDB <|-- PersonaRespuesta
```

**Qué mirar:**
- `PersonaCrear` no agrega nada: es igual a `Base`, pero existe para que la ruta tenga su propio nombre y poder crecer sin romper otros usos.
- Se reutiliza dentro de `PrestatarioCrear` y `PrestatarioRespuesta` (anidada).

### CL-6 · Esquemas de Prestatario

**Úsalo cuando:** Al escribir `prestatarios/schemas.py`. Muestra cómo se anida una Persona.

```mermaid
classDiagram
  class PrestatarioBase {
    +TipoPrestatario tipo
    +str matricula
    +int programa_id opcional
  }
  class PrestatarioCrear {
    +PersonaCrear persona
  }
  class PrestatarioActualizar {
    +TipoPrestatario tipo opcional
    +str matricula opcional
    +int programa_id opcional
    +bool activo opcional
    +PersonaActualizar persona opcional
  }
  class PrestatarioInDB {
    +int id
    +int persona_id
    +bool activo
  }
  class PrestatarioRespuesta {
    +PersonaRespuesta persona
  }
  class PrestatarioPagina {
    +list items
    +int total
    +int skip
    +int limit
  }
  PrestatarioBase <|-- PrestatarioCrear
  PrestatarioBase <|-- PrestatarioInDB
  PrestatarioInDB <|-- PrestatarioRespuesta
  PrestatarioPagina o-- PrestatarioRespuesta
  PrestatarioCrear ..> PersonaCrear : anida
  PrestatarioRespuesta ..> PersonaRespuesta : anida
  PrestatarioActualizar ..> PersonaActualizar : anida
```

**Qué mirar:**
- `activo` **no** está en `Crear` (nace activo) pero sí en `Actualizar`: así se desactiva (RN-20).
- La matrícula es texto, nunca número (PT §7.1).
- El service crea primero la `Persona` y luego el `Prestatario` con su `persona_id`.

### CL-7 · Esquemas de Artículo

**Úsalo cuando:** Al escribir `articulos/schemas.py`. Aquí `Crear` y `InDB` sí difieren bastante.

```mermaid
classDiagram
  class ArticuloBase {
    +str nombre hasta 90
    +str etiqueta hasta 30
    +str numero_serie hasta 50 opcional
    +str codigo_barras hasta 50
    +str descripcion hasta 500
    +int tipo_id
    +int anaquel_id
  }
  class ArticuloCrear {
    +CondicionArticulo condicion_actual
  }
  class ArticuloActualizar {
    +str nombre opcional
    +str etiqueta opcional
    +str numero_serie opcional
    +str codigo_barras opcional
    +str descripcion opcional
    +int tipo_id opcional
    +int anaquel_id opcional
    +CondicionArticulo condicion_actual opcional
    sin estado_operativo
  }
  class ArticuloInDB {
    +int id
    +EstadoOperativo estado_operativo
    +CondicionArticulo condicion_actual
    +str imagen_clave opcional
    +datetime fecha_alta
  }
  class ArticuloRespuesta {
    +bool disponible calculado
  }
  class ArticuloPagina {
    +list items
    +int total
    +int skip
    +int limit
  }
  ArticuloBase <|-- ArticuloCrear
  ArticuloBase <|-- ArticuloInDB
  ArticuloInDB <|-- ArticuloRespuesta
  ArticuloPagina o-- ArticuloRespuesta
```

**Qué mirar:**
- `estado_operativo` lo fija el servidor al crear (activo, o en revisión si llega dañado, RN-28); la baja es otro flujo (Fase 6), por eso `Actualizar` no lo tiene.
- `disponible` se calcula con estado, condición y entregas pendientes (PT §5.1).
- Los límites de longitud salen de PT §14.3.

### CL-8 · Esquemas de Préstamo, entrega y devolución

**Úsalo cuando:** Al escribir `prestamos/schemas.py`. No sigue el patrón estándar: el préstamo no se «actualiza», se entrega y se devuelve.

```mermaid
classDiagram
  class DetalleEntregaCrear {
    +int articulo_id
    +CondicionArticulo condicion_entrega
  }
  class PrestamoCrear {
    +int prestatario_id
    +int ubicacion_id
    +datetime fecha_limite opcional
    +list articulos
  }
  class DetalleDevolucionCrear {
    +int detalle_id
    +CondicionArticulo condicion_devolucion
    +str observacion_devolucion opcional
  }
  class DevolucionCrear {
    +list detalles
  }
  class PrestamoBase {
    +int prestatario_id
    +int ubicacion_id
    +datetime fecha_limite opcional
  }
  class PrestamoInDB {
    +int id
    +str folio
    +EstadoPrestamo estado
    +datetime fecha_prestamo
    +datetime fecha_cierre opcional
  }
  class DetallePrestamoRespuesta {
    +int id
    +int articulo_id
    +datetime fecha_entrega
    +CondicionArticulo condicion_entrega
    +datetime fecha_devolucion opcional
    +CondicionArticulo condicion_devolucion opcional
    +str observacion_devolucion opcional
    +bool pendiente calculado
  }
  class PrestamoRespuesta {
    +list detalles
    +int pendientes calculado
    +bool vencido calculado
  }
  class PrestamoPagina {
    +list items
    +int total
    +int skip
    +int limit
  }
  PrestamoBase <|-- PrestamoCrear
  PrestamoBase <|-- PrestamoInDB
  PrestamoInDB <|-- PrestamoRespuesta
  PrestamoCrear o-- DetalleEntregaCrear
  DevolucionCrear o-- DetalleDevolucionCrear
  PrestamoRespuesta o-- DetallePrestamoRespuesta
  PrestamoPagina o-- PrestamoRespuesta
```

**Qué mirar:**
- **No hay `PrestamoActualizar`:** no existe un PATCH de préstamos. Los cambios son la devolución (`DevolucionCrear`) y, en fases posteriores, acciones propias.
- No hay campo de observaciones de entrega (PT §14.1). Folio, fecha efectiva y operador los decide el servidor.
- `PrestamoCrear` exige al menos un artículo y sin repetidos (RN-03).
- `vencido` y `pendientes` son calculados; «vencido» no es un estado (ver ST-1).

### CL-9 · Esquemas de Catálogo

**Úsalo cuando:** Al escribir `catalogos/schemas.py`. Un solo conjunto de esquemas sirve a los cuatro catálogos (DRY).

```mermaid
classDiagram
  class TipoCatalogo {
    <<enum>>
    tipos-articulo
    anaqueles
    ubicaciones
    programas
  }
  class CatalogoBase {
    +str texto principal
    +str descripcion opcional
  }
  class CatalogoCrear
  class CatalogoActualizar {
    +str texto principal opcional
    +str descripcion opcional
    +bool activo opcional
  }
  class CatalogoInDB {
    +int id
    +bool activo
  }
  class CatalogoRespuesta
  CatalogoBase <|-- CatalogoCrear
  CatalogoBase <|-- CatalogoInDB
  CatalogoInDB <|-- CatalogoRespuesta
  TipoCatalogo ..> CatalogoRespuesta : elige el catálogo en la ruta
```

**Qué mirar:**
- En la Fase 1 solo se usa `CatalogoRespuesta` (los catálogos son de lectura); `Crear` y `Actualizar` llegan en la Fase 2.
- El «texto principal» es `nombre` en tipos y programas, `codigo` en anaqueles y `edificio` en ubicaciones; decide en la Fase 1 si lo normalizas a `nombre` en la respuesta.

---

## Diagramas de secuencia

### SQ-1 · POST /prestamos en la Fase 1

**Úsalo cuando:** Mientras cableas router, service y repositorios de memoria.

```mermaid
sequenceDiagram
  actor Op as Operador
  participant R as PrestamoRouter
  participant DP as dependencies
  participant S as PrestamoService
  participant PR as PrestatarioRepositorio
  participant AR as ArticuloRepositorio
  participant PM as PrestamoRepositorio
  Op->>R: POST /prestamos con cuerpo JSON
  R->>R: Pydantic valida PrestamoCrear
  R->>DP: Depends get_operador_actual y service
  DP-->>R: operador demo y service
  R->>S: crear(datos, operador_id)
  S->>PR: obtener(prestatario_id)
  PR-->>S: Prestatario o None
  S->>AR: obtener_varios(ids)
  AR-->>S: lista de Articulo
  S->>PM: articulos_con_entrega_pendiente(ids)
  PM-->>S: ids ocupados
  alt alguna validación falla
    S-->>R: lanza NoEncontradoError o ConflictoError
    R-->>Op: 404 o 409 (lo arma el handler)
  else todo válido
    S->>S: construye Prestamo, detalles, folio y Servicio
    S->>PM: guardar(prestamo)
    PM-->>S: prestamo con id
    S-->>R: Prestamo
    R-->>Op: 201 PrestamoRespuesta
  end
```

**Qué mirar:**
- Compara con FL-2: cada `alt` de aquí es un rombo de allá.
- El operador viene de `Depends(get_operador_actual)`; en la Fase 5 solo cambia ese proveedor.

### SQ-2 · Devolución parcial

**Úsalo cuando:** Mientras programas `devolver`.

```mermaid
sequenceDiagram
  actor Op as Operador
  participant R as PrestamoRouter
  participant S as PrestamoService
  participant PM as PrestamoRepositorio
  participant AR as ArticuloRepositorio
  Op->>R: POST /prestamos/12/devoluciones
  R->>S: devolver(12, datos, operador_id)
  S->>PM: obtener_con_detalles(12)
  PM-->>S: Prestamo con detalles
  S->>S: verifica pertenencia y que estén pendientes
  loop por cada detalle devuelto
    S->>S: detalle.registrar_devolucion(condicion, observacion, ahora)
    S->>AR: obtener(articulo_id)
    AR-->>S: Articulo
    S->>S: actualiza condición y estado si llegó dañado
    S->>AR: actualizar(articulo)
  end
  S->>S: crea Servicio de devolución
  S->>S: prestamo.recalcular_estado()
  S->>PM: guardar(prestamo)
  S-->>R: Prestamo
  R-->>Op: 200 PrestamoRespuesta con estado parcial o cerrado
```

**Qué mirar:**
- En la Fase 6 los cambios de artículos y préstamo van en **una sola transacción**.

### SQ-3 · GET /prestamos con filtros y paginación

**Úsalo cuando:** Al escribir `filtros.py` y `core/paginacion.py` (Fase 2).

```mermaid
sequenceDiagram
  actor Cl as Cliente
  participant R as PrestamoRouter
  participant S as PrestamoService
  participant PM as PrestamoRepositorio
  Cl->>R: GET /prestamos?estado=activo&skip=0&limit=20
  R->>R: construye PrestamoFiltros y PaginacionParams con Depends
  R->>S: listar(filtros, paginacion)
  S->>PM: listar(filtros, paginacion)
  PM->>PM: filtra y cuenta el total ANTES de paginar
  PM-->>S: items y total
  S-->>R: items y total
  R-->>Cl: 200 PrestamoPagina con items, total, skip y limit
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
  S-->>R: lanza ConflictoError
  R-->>H: la excepción sube sin atraparse
  H->>H: toma estado y código de la excepción
  H-->>MW: JSON con detail, error_code, status_code y correlation_id
  MW-->>Cl: 409 con X-Request-ID y X-Process-Time
```

**Qué mirar:**
- Ni el router ni el service hacen `try/except` para armar respuestas HTTP.

### SQ-5 · Objetivo de la Fase 6: POST /prestamos transaccional

**Úsalo cuando:** Como referencia de hacia dónde crece `crear`. No lo implementes en la Fase 1.

```mermaid
sequenceDiagram
  actor Op as Operador
  participant R as Router
  participant AU as Sesión y roles
  participant S as PrestamoService
  participant UW as Unidad de trabajo
  participant DB as MySQL
  Op->>R: POST /prestamos con Idempotency-Key
  R->>AU: valida cookie de sesión y rol
  AU-->>R: operador
  R->>S: crear(datos, operador_id, clave)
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
      S-->>R: ConflictoError
      R-->>Op: 409
    else todo válido
      S->>DB: inserta préstamo, detalles y servicio
      S->>DB: inserta registro de auditoría
      S->>UW: commit
      S-->>R: Prestamo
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
  participant UR as UsuarioRepositorio
  participant SR as SesionRepositorio
  U->>R: POST /auth/login con correo y contraseña
  R->>S: iniciar_sesion(correo, contrasena)
  S->>UR: buscar_por_correo(correo)
  UR-->>S: Usuario o None
  alt no existe, inactivo o contraseña incorrecta
    S-->>R: ErrorDeAutenticacion (mensaje genérico)
    R-->>U: 401
  else válido
    S->>SR: crear(usuario_id, expiración)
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
  participant R as AsistenteRouter
  participant S as AsistenteService
  participant LL as Modelo de IA
  participant T as Herramientas cerradas
  participant Q as Servicios de consulta
  A->>R: POST /asistente/mensajes
  R->>R: exige rol administrador
  R->>S: responder(mensaje, admin)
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
  participant P as prestamo-nuevo.page
  participant A as prestamos.api
  participant I as error.interceptor
  participant B as Backend
  Op->>P: confirma la entrega
  P->>P: deshabilita el botón y genera la clave de idempotencia
  P->>A: crear(borrador, clave)
  A->>B: POST /api/v1/prestamos con Idempotency-Key
  alt todo disponible
    B-->>A: 201 con el préstamo
    A-->>P: PrestamoRespuesta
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

**Úsalo cuando:** Al implementar `recalcular_estado` y los filtros por estado.

```mermaid
stateDiagram-v2
  [*] --> activo : entrega registrada
  activo --> parcial : se devuelve parte de los artículos
  parcial --> parcial : otra devolución parcial
  activo --> cerrado : se devuelven todos de una vez
  parcial --> cerrado : se devuelve el último pendiente
  cerrado --> [*]
```

**Qué mirar:**
- El estado **se calcula** a partir de los detalles; nunca lo envía el cliente.
- «Vencido» no es un estado: es un campo calculado (fecha límite pasada y con pendientes).
