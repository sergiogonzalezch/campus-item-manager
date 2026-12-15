// ===============================================================================================
// ARCHIVO: frontend/src/app/shared/ui/tabla-paginada.component.ts
// CAPA: Compartido · UI   ·   FASE: 3
// -----------------------------------------------------------------------------------------------
// FUNCIÓN
//   Tabla reutilizable con paginación del servidor sobre p-table.
//
// QUÉ VA AQUÍ
//   - Inputs: columnas, items, total, cargando. Output: cambioPagina({skip, limit}).
//   - Usa p-table en modo lazy; plantilla de celdas proyectada por quien la usa.
//   - Estados: cargando, vacío y con datos.
//
// CÓMO CONSTRUIRLO (en este orden)
//   1. Escribe la tabla con columnas genéricas.
//   2. Conecta el evento de p-table con paginacion.ts.
//   3. Agrega el estado vacío.
//
// NO VA AQUÍ
//   - Conocer prestatarios, artículos o préstamos.
//
// REFERENCIAS
//   PrimeNG: Table (lazy)
// ===============================================================================================

// Marca el archivo como módulo de TypeScript. Bórralo cuando agregues tu primer import o export.
export {};
