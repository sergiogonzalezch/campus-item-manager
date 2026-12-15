// ===============================================================================================
// ARCHIVO: frontend/src/app/core/errors/app-error.ts
// CAPA: Núcleo · Errores   ·   FASE: 2
// -----------------------------------------------------------------------------------------------
// FUNCIÓN
//   Modelo del error que la interfaz entiende.
//
// QUÉ VA AQUÍ
//   - Interfaz AppError: estado, mensaje, codigo, idCorrelacion y detalles opcionales (por
//     ejemplo, ids de artículos en conflicto).
//   - Una función que construye AppError desde HttpErrorResponse, leyendo el formato del backend:
//     detail, error_code, status_code y correlation_id.
//   - Caso sin respuesta (red caída) con mensaje propio.
//
// CÓMO CONSTRUIRLO (en este orden)
//   1. Define la interfaz.
//   2. Escribe la función de conversión con los tres casos: error del backend, error de
//      validación 422 y error de red.
//
// NO VA AQUÍ
//   - Mostrar avisos (lo hace el notificador).
//
// REFERENCIAS
//   Backend: core/error_handlers.py y PT §14
// ===============================================================================================

// Marca el archivo como módulo de TypeScript. Bórralo cuando agregues tu primer import o export.
export {};
