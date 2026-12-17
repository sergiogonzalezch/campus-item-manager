# Campus Item Manager

Sistema de préstamos de equipo para un campus universitario: inventario de artículos, prestatarios (estudiantes, docentes y personal administrativo) y préstamos con entrega múltiple y devolución parcial.

Monorepo con **backend** en FastAPI y **frontend** en Angular, construido en 12 fases semanales siguiendo el workbook *Backend Python Developer Bootcamp* de NIEVA.

> **Estado:** Fase 1 completada · Fase 2 en curso. La API de la Fase 1 funciona con 14 endpoints y datos **en memoria**: se pierden al reiniciar. La base de datos llega en las Fases 3 y 4, y la autenticación en la 5. Ver el [cronograma](docs/cronograma.md).

## Qué hace hoy

| Recurso | Qué permite | Reglas destacadas |
|---|---|---|
| Catálogos | Consultar tipos de artículo, anaqueles, ubicaciones de uso y programas educativos | Sembrados al arrancar, de solo lectura en esta fase |
| Prestatarios | Alta con su persona, consulta, listado, edición y desactivación | Matrícula única; el personal administrativo no tiene programa; nunca se borran |
| Artículos | Alta, consulta, listado y edición, con disponibilidad calculada | Etiqueta y código de barras únicos; un artículo dañado entra en revisión; un artículo prestado no cambia de condición |
| Préstamos | Entrega de varios artículos a la vez y devolución total o parcial | Todo o nada; un artículo no se presta si está prestado, en revisión o dañado; el préstamo se cierra solo al devolver el último |

## Stack

| Capa | Tecnología |
|---|---|
| Backend | Python 3.13, FastAPI, Pydantic v2, pydantic-settings, uv |
| Calidad backend | ruff (lint y formato), mypy, import-linter (reglas de capas y módulos) |
| Frontend | Angular 22 (standalone, signals, sin zone.js), PrimeNG, Tailwind CSS v4 |
| Contrato | OpenAPI → tipos TypeScript generados (`contracts/`) |
| Próximas fases | MySQL 8, SQLAlchemy, Alembic, sesiones con cookie, Docker, CI |

## Arranque rápido

**Requisitos:** Python 3.13 y [uv](https://docs.astral.sh/uv/) para el backend; Node.js 22.22+ o 24.15+ (versiones LTS) para el frontend.

```bash
# Terminal 1 · backend
cd backend
uv sync
cp .env.example .env                       # en Windows (cmd): copy .env.example .env
uv run uvicorn app.main:app --reload       # http://127.0.0.1:8000/docs

# Terminal 2 · frontend
cd frontend
npm install
npm start                                  # http://localhost:4200
```

En la Fase 1 el frontend solo se inicializa: la página carga en blanco porque aún no hay pantallas. Toda la funcionalidad se prueba desde **http://127.0.0.1:8000/docs**.

## Probar la API

Un préstamo completo, de punta a punta. Los catálogos ya traen datos, así que `item_type_id`, `shelf_id`, `program_id` y `location_id` pueden ser `1`.

```bash
API=http://127.0.0.1:8000/api/v1

# 1. Registrar un prestatario con su persona
curl -X POST $API/borrowers -H "Content-Type: application/json" -d '{
  "type": "student", "institutional_id": "0012345", "program_id": 1,
  "person": {"given_names": "Ana", "first_surname": "Lopez"}}'

# 2. Registrar un artículo
curl -X POST $API/items -H "Content-Type: application/json" -d '{
  "name": "Laptop Dell", "asset_tag": "INV-001", "barcode": "750100",
  "item_type_id": 1, "shelf_id": 1, "current_condition": "good"}'

# 3. Prestarlo
curl -X POST $API/loans -H "Content-Type: application/json" -d '{
  "borrower_id": 1, "location_id": 1,
  "items": [{"item_id": 1, "checkout_condition": "good"}]}'

# 4. Devolverlo (cierra el préstamo)
curl -X POST $API/loans/1/returns -H "Content-Type: application/json" -d '{
  "items": [{"loan_item_id": 1, "return_condition": "good"}]}'
```

> En Windows con Git Bash, si el cuerpo lleva acentos, mándalo desde un archivo en UTF-8 (`--data-binary @body.json`). Si no, la petición llega mal codificada y responde 400.

### Endpoints de la Fase 1

| Método | Ruta | Respuestas |
|---|---|---|
| GET | `/` | 200 (health check) |
| GET | `/api/v1/catalogs/{type}` | 200 · 422 (`item-types`, `shelves`, `locations`, `programs`) |
| GET · POST | `/api/v1/borrowers` | 200 · 201, 404, 409, 422 |
| GET · PATCH | `/api/v1/borrowers/{id}` | 200, 404, 409, 422 |
| GET · POST | `/api/v1/items` | 200 · 201, 404, 409, 422 |
| GET · PATCH | `/api/v1/items/{id}` | 200, 404, 409, 422 |
| GET · POST | `/api/v1/loans` | 200 · 201, 404, 409, 422 |
| GET | `/api/v1/loans/{id}` | 200, 404 |
| POST | `/api/v1/loans/{id}/returns` | 200, 404, 409, 422 |

### Errores

Los errores de negocio tienen siempre la misma forma. El mensaje está en español porque lo ve la persona usuaria:

```json
{
  "detail": "Hay artículos no disponibles",
  "status_code": 409,
  "details": {"items": [{"item_id": 1, "asset_tag": "INV-001", "reason": "Tiene una entrega pendiente"}]}
}
```

| Código | Significa | Ejemplo |
|---|---|---|
| 404 | Algo referenciado no existe | Prestatario o artículo inexistente |
| 409 | El estado actual lo impide; más tarde puede funcionar | Artículo ya prestado, prestatario inactivo, matrícula duplicada |
| 422 | El pedido rompe una regla y siempre fallará igual | Campo extra o inválido, artículo repetido, fecha límite en el pasado |

## Arquitectura

Cada módulo del backend (`catalogs`, `people`, `borrowers`, `items`, `loans`) tiene las mismas capas:

```text
routes  →  services  →  repositories (Protocol)  →  models
  │           │                │
  │           │                └─ implementado en app/infrastructure/: memoria hoy, SQL en la Fase 4
  │           └─ reglas de negocio y errores de dominio; no importa FastAPI
  └─ HTTP: valida con schemas, delega y responde; sin reglas de negocio
```

- El backend se organiza por capas: `app/enums/`, `models/`, `schemas/`, `filters/`, `repositories/`, `services/` y `api/v1/routes/`, con nombres que no se repiten entre capas (`item.py`, `item_service.py`…; [ADR-0003](docs/adr/0003-estructura-por-capas.md)).
- `app/repositories/` guarda solo los **contratos** (`Protocol`). Las implementaciones viven en `app/infrastructure/memory/` (y `sql/` en la Fase 4). Ninguna capa de dominio las importa; `api/dependencies.py` es el único lugar que elige cuál recibe cada service ([ADR-0001](docs/adr/0001-repositorios-en-infrastructure.md)).
- Los módulos se comunican por sus **services**, no por sus repositorios. Para no crear ciclos, `items` declara un contrato (`PendingCheckoutReader`) y `loans` lo cumple.
- Un solo handler en `main.py` convierte los errores de dominio en respuestas HTTP.

Los detalles y diagramas están en [`docs/Instruction.md`](docs/Instruction.md) y [`docs/diagramas.md`](docs/diagramas.md).

## Calidad

```bash
cd backend
uv run ruff format . && uv run ruff check . && uv run mypy app && uv run lint-imports

cd frontend
npm run build
```

Las pruebas automatizadas llegan en la Fase 7. En la Fase 1 los criterios de aceptación se verificaron con curl contra el servidor.

## Convenciones

- **Código en inglés:** identificadores, rutas, campos JSON y valores de enums. El glosario español → inglés está en [`docs/Instruction.md` §13](docs/Instruction.md).
- **En español:** los mensajes para la persona usuaria, la documentación y los commits.
- **Un commit por paso**, con el prefijo de la fase: `F1: crear módulos de artículos y préstamos`.
- **Configuración por variables de entorno** con el prefijo `CIM_` (ver `backend/.env.example`). El archivo `.env` no se versiona.

## Estructura

```text
campus-item-manager/
├── backend/     API en FastAPI · app/core, app/api, una carpeta por capa (models, services…), app/infrastructure/
├── frontend/    Aplicación Angular (se construye a partir de la Fase 2)
├── contracts/   openapi.json: contrato generado por el backend y consumido por el frontend
└── docs/        Instrucciones, cronograma, diagramas y decisiones de arquitectura (adr/)
```

## Documentos

| Documento | Para qué |
|---|---|
| [`docs/Instruction.md`](docs/Instruction.md) | Organización del monorepo, reglas de capas y glosario. **Léelo primero** |
| [`docs/cronograma.md`](docs/cronograma.md) | Las 12 fases: qué entra, qué no y sus criterios de aceptación |
| [`docs/diagramas.md`](docs/diagramas.md) | 25 diagramas de flujo, clases, secuencia y estados |
| [`docs/frontend-Instruction.md`](docs/frontend-Instruction.md) | Guía del frontend |
| [`docs/adr/`](docs/adr/) | Decisiones de arquitectura |

`docs/cronograma.html` y `docs/diagramas.html` son las versiones para leer en el navegador; se regeneran con `python docs/tools/build_html.py` y no se editan a mano.
