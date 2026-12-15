# Campus Item Manager

Monorepo del sistema de préstamos de equipo universitario: **backend** (FastAPI) y **frontend** (Angular).

```text
campus-item-manager/
├── backend/     API en Python (FastAPI).
├── frontend/    Aplicación web en Angular 22 + PrimeNG + Tailwind.
├── contracts/   openapi.json: contrato generado por el backend y usado por el frontend.
└── docs/        Toda la documentación: Instruction.md (léelo primero), frontend-Instruction.md,
                 cronograma, diagramas y decisiones de arquitectura (adr/).
```

## Arranque rápido (dos terminales)

```bash
# Terminal 1 · backend
cd backend
uv sync
cp .env.example .env
uv run uvicorn app.main:app --reload      # http://127.0.0.1:8000/docs

# Terminal 2 · frontend
cd frontend
npm install
npm start                                  # http://localhost:4200
```

En la Fase 1 solo el backend tiene trabajo; el frontend se inicializa y se comprueba que compila.

## Documentos

| Documento | Para qué |
|---|---|
| `docs/Instruction.md` | Cómo está organizado el monorepo, reglas de capas y modos de trabajo |
| `docs/frontend-Instruction.md` | Guía del frontend |
| `docs/cronograma.md` y `.html` | 12 fases, qué se hace en cada una (backend y frontend) |
| `docs/diagramas.md` y `.html` | Flujos, clases y secuencias |
| `docs/adr/` | Decisiones de arquitectura |
