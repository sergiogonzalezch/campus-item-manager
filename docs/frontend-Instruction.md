# frontend-Instruction.md · Guía del frontend (Angular)

> **Versión 1.3 · 21 de diciembre de 2026.** Complementa `Instruction.md` (en esta misma carpeta, `docs/`). Lee primero el apartado 1.

## 1. Forma de trabajo

- **Solo lo que pida la fase.** Cada fase del `docs/cronograma.md` tiene una «Pista frontend». No adelantes pantallas, rutas ni dependencias de fases posteriores (YAGNI).
- **Fase 1: solo se inicializa.** No se edita ninguna plantilla ni se construye ninguna pantalla.
- Los archivos de `src/app/` son hoy **plantillas con comentarios** (más `export {};` para que TypeScript las trate como módulos). Léelas: dicen qué va, cómo construirlo y qué no va. Al implementar un archivo, reemplaza el bloque por el código y deja un comentario breve de cabecera.
- Si algo contradice al backend o al contrato (`contracts/openapi.json`), **no lo resuelvas en el frontend**: señálalo y pide una decisión.
- Commits pequeños: un commit por paso, mensajes `F2-front: create interceptor de errores`.

## 2. Stack y por qué

| Pieza | Elección | Motivo |
|---|---|---|
| Framework | **Angular 22**, componentes standalone, signals, **sin zone.js** | Versión estable vigente; sin NgModules ni deuda de migración |
| Componentes de UI | **Angular Material 22** (Material 3) y su CDK | Tabla con paginador, formularios, diálogos, stepper, selector de fecha y avisos (snack bar); oficial de Angular y MIT (D-14) |
| Diseño y maquetación | **Tailwind CSS v4** | Layout y espaciado con clases; los colores son los del tema de Material; los componentes vienen de Angular Material |
| Gráficas | **Chart.js** con un componente propio | Material no trae gráficas (Fase 8, D-15) |
| Iconos | **Material Symbols** (paquete `material-symbols`, servido localmente) | `<mat-icon>` con el nombre del símbolo, por ejemplo `home` |
| Tipos de la API | **openapi-typescript** (se ejecuta con `npx`) | El contrato se define una vez en el backend |
| Pruebas | **Vitest** (viene con Angular) | Corredor oficial de Angular desde la v21 |
| Formato | **Prettier** | Ya configurado (`.prettierrc`) |

Decisiones D-12 a D-16 del `docs/cronograma.md`. No agregues otra biblioteca de componentes ni de estado (NgRx, Akita): las señales bastan (KISS).

## 3. Comandos

Todos desde `frontend/`:

```bash
npm install
npm start               # http://localhost:4200, proxy /api → http://127.0.0.1:8000
npm run build           # producción en dist/
npm test                # Vitest (desde la Fase 7 hay pruebas; antes no hay archivos .spec)
npm run api:types       # regenera src/app/api/schema.d.ts desde ../contracts/openapi.json
npm run format          # Prettier
```

## 4. Estructura de carpetas

Cada línea indica la fase en la que **se escribe por primera vez** y su capa.

```text
frontend/
├── src/
│   ├── app/
│   │   ├── core/
│   │   │   ├── api/
│   │   │   │   ├── api-base.ts                      # F2 · Núcleo · API
│   │   │   │   └── pagination.ts                    # F3 · Núcleo · API
│   │   │   ├── auth/
│   │   │   │   ├── auth.api.ts                      # F5 · Núcleo · Sesión
│   │   │   │   ├── auth.guard.ts                    # F5 · Núcleo · Guardia
│   │   │   │   ├── role.guard.ts                    # F5 · Núcleo · Guardia
│   │   │   │   └── session.store.ts                 # F5 · Núcleo · Sesión
│   │   │   ├── errors/
│   │   │   │   ├── app-error.ts                     # F2 · Núcleo · Errores
│   │   │   │   ├── error.interceptor.ts             # F2 · Núcleo · Interceptor (equivale al middleware)
│   │   │   │   ├── notifier.service.ts              # F2 · Núcleo · Avisos
│   │   │   │   └── toast.component.ts               # F2 · Núcleo · Contenido del aviso
│   │   │   └── layout/
│   │   │       ├── not-found.page.ts                # F2 · Núcleo · Página 404
│   │   │       ├── shell.component.ts               # F2 · Núcleo · Layout
│   │   │       ├── sidebar.component.ts             # F2 · Núcleo · Layout
│   │   │       └── topbar.component.ts              # F2 · Núcleo · Layout
│   │   ├── features/
│   │   │   ├── analytics/
│   │   │   │   └── analytics.routes.ts              # F8 · Feature · Rutas
│   │   │   ├── items/
│   │   │   │   ├── pages/
│   │   │   │   │   ├── items-form.page.ts           # F4 · Feature · Página
│   │   │   │   │   └── items-list.page.ts           # F4 · Feature · Página
│   │   │   │   ├── items.api.ts                     # F4 · Feature · Servicio HTTP
│   │   │   │   ├── items.filters.ts                 # F4 · Feature · Filtros
│   │   │   │   ├── items.models.ts                  # F4 · Feature · Modelos
│   │   │   │   └── items.routes.ts                  # F4 · Feature · Rutas
│   │   │   ├── assistant/
│   │   │   │   └── assistant.page.ts                # F12 · Feature · Página
│   │   │   ├── catalogs/
│   │   │   │   ├── pages/
│   │   │   │   │   └── catalogs.page.ts             # F2 · Feature · Página
│   │   │   │   ├── catalog-options.service.ts       # F4 · Feature · Servicio
│   │   │   │   ├── catalogs.api.ts                  # F2 · Feature · Servicio HTTP
│   │   │   │   ├── catalogs.models.ts               # F2 · Feature · Modelos
│   │   │   │   └── catalogs.routes.ts               # F2 · Feature · Rutas
│   │   │   ├── login/
│   │   │   │   └── login.page.ts                    # F5 · Feature · Página
│   │   │   ├── loans/
│   │   │   │   ├── components/
│   │   │   │   │   ├── return-form.component.ts     # F6 · Feature · Componente
│   │   │   │   │   └── item-selector.component.ts   # F6 · Feature · Componente
│   │   │   │   ├── pages/
│   │   │   │   │   ├── loan-detail.page.ts          # F6 · Feature · Página
│   │   │   │   │   ├── new-loan.page.ts             # F6 · Feature · Página
│   │   │   │   │   └── loans-list.page.ts           # F6 · Feature · Página
│   │   │   │   ├── loans.api.ts                     # F6 · Feature · Servicio HTTP
│   │   │   │   ├── loans.filters.ts                 # F6 · Feature · Filtros
│   │   │   │   ├── loans.models.ts                  # F6 · Feature · Modelos
│   │   │   │   └── loans.routes.ts                  # F6 · Feature · Rutas
│   │   │   └── borrowers/
│   │   │       ├── pages/
│   │   │       │   ├── borrowers-form.page.ts       # F3 · Feature · Página
│   │   │       │   └── borrowers-list.page.ts       # F3 · Feature · Página
│   │   │       ├── borrowers.api.ts                 # F3 · Feature · Servicio HTTP
│   │   │       ├── borrowers.filters.ts             # F3 · Feature · Filtros
│   │   │       ├── borrowers.models.ts              # F3 · Feature · Modelos
│   │   │       └── borrowers.routes.ts              # F3 · Feature · Rutas
│   │   ├── shared/
│   │   │   ├── pipes/
│   │   │   │   └── institutional-date.pipe.ts       # F3 · Compartido · Pipe
│   │   │   └── ui/
│   │   │       ├── filter-bar.component.ts          # F3 · Compartido · UI
│   │   │       ├── confirm-dialog.service.ts        # F4 · Compartido · UI
│   │   │       ├── error-alert.component.ts         # F2 · Compartido · UI
│   │   │       ├── status-badge.component.ts        # F4 · Compartido · UI
│   │   │       ├── page-header.component.ts         # F2 · Compartido · UI
│   │   │       └── paginated-table.component.ts     # F3 · Compartido · UI
│   │   ├── app.config.ts                            # F2 · Arranque · Proveedores globales
│   │   ├── app.routes.ts                            # F2 · Arranque · Rutas
│   │   └── app.ts                                   # F2 · Arranque · Componente raíz
│   ├── environments/
│   │   └── environment.ts                           # configuración real
│   ├── index.html                                   # configuración real
│   ├── main.ts                                      # F2 · Arranque
│   ├── material-theme.scss                          # F2 · Tema de Angular Material
│   └── styles.css                                   # F2 · Tailwind y colores del tema
├── .postcssrc.json                                  # configuración real
├── angular.json                                     # configuración real
├── package.json                                     # configuración real
├── proxy.conf.json                                  # configuración real
└── tsconfig*.json                                   # configuración real
```

Carpetas que aparecen cuando una fase las pida y siguen la misma forma: `features/analytics/` (consultas, estadísticas, informes y panel), `features/loans/` (más páginas de baja y reactivación en la Fase 6), `src/app/**/*.spec.ts` (Fase 7).

## 5. Capas y regla de dependencias

| Capa | Dónde | Responsabilidad | Puede importar |
|---|---|---|---|
| **Rutas** | `app.routes.ts`, `*.routes.ts` | Mapa de URL → página, carga diferida | páginas (con `loadComponent`), guardias |
| **Páginas** | `pages/*.page.ts` | Una pantalla: estado con signals y formularios | `components`, `shared`, `*.api`, `*.filters`, `core` |
| **Componentes** | `components/`, `shared/ui/` | Presentación sin HTTP | `shared`, Angular Material |
| **Servicios HTTP** | `*.api.ts` | Una función por endpoint | `core/api`, `*.models`, `HttpClient` |
| **Modelos** | `*.models.ts`, `schema.d.ts` | Tipos | solo tipos |
| **Filtros** | `*.filters.ts` | Forma de los filtros de una lista | `core/api/pagination` |
| **Interceptores y guardias** | `core/errors`, `core/auth` | Equivalen al middleware y las dependencias del backend | `core` |

```text
ruta → página → (componentes · *.api · *.filters) → core/api → interceptores → backend
```

Reglas que no se rompen:

1. **Las reglas de negocio no se escriben en el frontend.** Disponibilidad, estados, vencidos e indicadores vienen calculados del backend.
2. **Una página no usa `HttpClient`.** Siempre pasa por un `*.api.ts`.
3. **Una feature no importa de otra feature.** Lo común sube a `shared/` o `core/`. Excepción permitida: `loans` puede usar `items.api` y `borrowers.api` para sus selectores.
4. **Los tipos de la API no se escriben a mano:** se importan de `schema.d.ts` mediante alias en `*.models.ts`.
5. **Un error del backend se muestra con su `correlation_id`** para que sea rastreable.
6. **Nada de `innerHTML` con datos de usuario** ni de la API.

## 6. Convenciones

| Tema | Convención |
|---|---|
| Archivos | `name.page.ts`, `name.component.ts`, `name.api.ts`, `name.models.ts`, `name.filters.ts`, `name.routes.ts`, `name.service.ts`, `name.store.ts`, `name.guard.ts`, `name.interceptor.ts`, `name.pipe.ts` |
| Clases | `PrestamosListaPage`, `TablaPaginadaComponent`, `PrestamosApi` (sin sufijo Service en las `*.api`) |
| Selectores | prefijo `app-`, en kebab-case |
| Estado | `signal`, `computed`, `resource` para lecturas; nada de `BehaviorSubject` salvo que RxJS aporte algo claro |
| Plantillas | control de flujo `@if`, `@for` (con `track`), `@switch`; nunca `*ngIf` |
| Formularios | Reactive Forms tipados. Las mismas longitudes máximas que el backend |
| Inyección | `inject()` en lugar de constructor |
| Idioma | Dominio en español (`loans`, `items`), términos técnicos en inglés |
| Fechas | Llegan en UTC; se muestran con `fechaInstitucional` (zona `America/Mexico_City`) |
| Archivos de plantilla | En línea mientras tengan menos de unas 30 líneas; después `.html` y `.css` aparte |
| Commits | Un commit por paso, en español, con prefijo de fase: `F3-front: …` |

## 7. Diseño y estilos

- **Maquetación con Tailwind** (`flex`, `grid`, `gap-4`, `p-4`…); **componentes con Angular Material**. Escribe CSS propio solo si ninguna de las dos lo resuelve.
- **Tema:** `material-theme.scss` define la paleta, la tipografía y la densidad con `mat.theme()`. Emite las variables `--mat-sys-*`.
- **Colores:** usa los de Tailwind que apuntan al tema (`bg-surface-container`, `text-on-surface-variant`, `border-outline-variant`, `bg-error-container`…), definidos en `@theme` de `styles.css`. No uses la paleta fija de Tailwind (`gray-500`), que no cambia con el modo oscuro.
- **Estilos de Material frente a Tailwind:** los de Material no van en capa y ganan a las utilidades. Para cambiar un componente, usa sus variables (`--mat-…`) o, como último recurso, el modificador `!` de Tailwind (`size-12!`).
- **Sin preflight:** Tailwind se importa sin su reinicio de estilos; `styles.css` solo fija `box-sizing: border-box`.
- **Modo oscuro:** clase `.app-dark` en `<html>`, que cambia `color-scheme`; el tema resuelve cada color con `light-dark()`. El alternador está en la barra superior.
- **Accesibilidad mínima:** todo control con etiqueta, orden de foco lógico, contraste suficiente, mensajes de error asociados al campo.
- **Estados siempre cubiertos:** cargando, vacío, error y con datos.
- Consulta el prototipo estático v0.7 como **referencia visual**; no se porta tal cual.

## 8. Contrato y tipos

```text
backend → scripts/export_openapi.py → contracts/openapi.json → npm run api:types → src/app/api/schema.d.ts
```

Ver FL-6 en `docs/diagramas.md`. `schema.d.ts` se versiona. Si un `npm run build` falla después de regenerar los tipos, el backend cambió el contrato: adapta los `*.api.ts` y las páginas afectadas.

## 9. Cómo se aplican SOLID, YAGNI, DRY y KISS

| Principio | En el frontend |
|---|---|
| **S** | Un archivo, una razón de cambio: `*.api.ts` cambia si cambia el endpoint; la página si cambia la pantalla |
| **O** | Una feature nueva se agrega con una línea en `app.routes.ts` y una entrada en el menú |
| **L / I** | Los componentes de `shared/ui` reciben solo los `input()` que usan; no dependen de una entidad |
| **D** | Las páginas dependen de `*.api` inyectadas, que se pueden sustituir en pruebas |
| **YAGNI** | Sin NgRx, sin biblioteca de formularios, sin SSR, sin PWA, sin i18n hasta que se pida |
| **DRY** | Tabla paginada, barra de filtros, badge de estado, notificador y conversión de filtros a parámetros se escriben una vez |
| **KISS** | Signals y servicios simples; un componente por responsabilidad |

## 10. Pruebas (desde la Fase 7)

- Vitest con detección de cambios sin zone.js (`provideZonelessChangeDetection` ya es el modo por defecto).
- Se prueban: `*.api.ts` (con `HttpTestingController`), el interceptor de errores, las guardias y los componentes críticos de entrega y devolución.
- No se prueban los componentes de Angular Material ni la maquetación.

## 11. Pista frontend por fase

El detalle y los criterios de aceptación están en `docs/cronograma.md`.

**Fase 1**

- Solo se inicializa: `npm install`, `npm run build` y `npm start`. No se construye ninguna pantalla ni se edita ninguna plantilla.
- Revisar `docs/frontend-Instruction.md` y la estructura de plantillas.
- [ ] `npm install` y `npm run build` terminan sin errores.
- [ ] `npm start` levanta http://localhost:4200 (la página queda en blanco: aún no hay pantallas).

**Fase 2**

- Exportar el contrato de la API a `contracts/openapi.json` y generar los tipos TypeScript (`npm run api:types`).
- Armar el shell: tema de Angular Material, barra lateral y superior, ruta raíz y página 404.
- Cliente HTTP base, interceptor de errores (formato `detail`, `error_code`, `correlation_id`) y notificaciones (toasts).
- Primera pantalla de solo lectura: catálogos.
- [x] Los tipos de `schema.d.ts` coinciden con los esquemas del backend.
- [x] Un error 409 o 422 del backend se muestra como aviso legible con su ID de correlación.

**Fase 3**

- Pantallas de Prestatarios: lista con filtros y paginación, alta, edición y desactivación.
- Componente reutilizable de tabla paginada y de barra de filtros (se reutilizan en las demás pantallas).
- [ ] Se puede dar de alta y desactivar un prestatario desde la interfaz.
- [ ] La tabla paginada no se reescribe en fases posteriores.

**Fase 4**

- Pantallas de Artículos: lista con filtros, alta, edición, indicador de disponibilidad y de estado.
- Selectores de catálogos (tipo y anaquel) compartidos.
- [ ] Las reglas de unicidad (etiqueta, código de barras) se muestran junto al campo correspondiente.

**Fase 5**

- Pantalla de inicio de sesión, almacén de sesión con signals, guardias de ruta y de rol, y menú según el rol.
- Las peticiones envían la cookie de sesión; un 401 lleva al inicio de sesión.
- [ ] Un operador no ve ni alcanza las rutas de administrador.
- [ ] Cerrar sesión limpia el estado y redirige.

**Fase 6**

- Entrega de préstamo: selector de prestatario, ubicación y equipos (con búsqueda), resumen y confirmación.
- Devolución: formulario por artículo con condición y observación; vista del estado parcial o cerrado.
- Manejo del 409: lista de artículos no disponibles con la razón. Baja y reactivación de artículos con motivo; carga de imagen.
- [ ] Una entrega con un artículo ocupado muestra cuál y por qué, y no pierde lo capturado.
- [ ] El botón de confirmar se deshabilita durante el envío (evita doble clic).

**Fase 7**

- Pruebas con Vitest de servicios API, interceptor de errores, guardias y de los componentes de entrega y devolución.
- Revisión de accesibilidad básica (foco, etiquetas, contraste) en las pantallas de préstamos.
- [ ] `npm test` pasa.
- [ ] Los formularios se pueden completar solo con teclado.

**Fase 8**

- Pantallas de consultas y estadísticas con filtros compartidos, tablas y gráficas (Chart.js con un componente propio).
- Tipos de gráfica elegidos según el dato: barras, líneas, dispersión, mapa de calor si aplica; exportar a CSV.
- [ ] Los números mostrados son los del backend, sin recalcularlos en el navegador.

**Fase 9**

- Descarga de informes y comprobantes (PDF) y panel con indicadores clave.
- Estados de carga, vacíos y error en todas las pantallas de análisis.
- [ ] El comprobante de un préstamo se descarga y abre correctamente.

**Fase 10**

- Build de producción servido por nginx con proxy a `/api`; imagen Docker del frontend y servicio en `docker-compose.yml`.
- Pipeline de CI del frontend: instalar, compilar y probar.
- [ ] `docker compose up` levanta backend, base de datos y frontend.
- [ ] El CI falla si el build o las pruebas fallan.

**Fase 11**

- Cabeceras de seguridad en nginx (CSP, X-Frame-Options, etc.) y revisión de entradas que se muestran como HTML.
- Registro de errores del navegador con el ID de correlación; presupuestos de tamaño del bundle.
- [ ] La CSP no rompe la app; no hay `innerHTML` con datos del usuario.

**Fase 12**

- Panel de chat del asistente, visible solo para administradores: mensajes, indicador de trabajo y errores.
- Revisión final: textos, accesibilidad, rutas huérfanas y limpieza.
- [ ] Un operador no ve el panel del asistente.
- [ ] Las respuestas se muestran como texto, nunca como HTML sin sanear.

## 12. Lista de arranque

- [ ] `npm install` termina sin errores.
- [ ] `npm run build` termina sin errores.
- [ ] `npm start` levanta http://localhost:4200 (página en blanco en la Fase 1).
- [ ] Leídos los apartados 1, 5 y 8 de este documento.
- [ ] Revisados los diagramas FL-6, FL-7 y SQ-8.
- [ ] Confirmada la decisión D-14 (Angular Material y Tailwind).
