// ===============================================================================================
// ARCHIVO: frontend/src/app/features/prestamos/prestamos.api.ts
// CAPA: Feature · Servicio HTTP   ·   FASE: 6
// -----------------------------------------------------------------------------------------------
// FUNCIÓN
//   Llamadas HTTP de préstamos.
//
// QUÉ VA AQUÍ
//   - listar(filtros, paginacion), obtener(id), crear(datos, claveIdempotencia) y devolver(id,
//     datos).
//
// CÓMO CONSTRUIRLO (en este orden)
//   1. Escribe lectura, luego crear y devolver.
//   2. En crear genera la clave de idempotencia una vez por intento de envío (crypto.randomUUID)
//      y la envía en el encabezado Idempotency-Key.
//
// NO VA AQUÍ
//   - Reglas de disponibilidad (son del servidor).
//
// REFERENCIAS
//   Backend: SQ-1 y SQ-5
// ===============================================================================================

// Marca el archivo como módulo de TypeScript. Bórralo cuando agregues tu primer import o export.
export {};
