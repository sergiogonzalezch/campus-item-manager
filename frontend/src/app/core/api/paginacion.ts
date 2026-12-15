// ===============================================================================================
// ARCHIVO: frontend/src/app/core/api/paginacion.ts
// CAPA: Núcleo · API   ·   FASE: 3
// -----------------------------------------------------------------------------------------------
// FUNCIÓN
//   Tipos y utilidades de paginación y filtros compartidos por todas las listas.
//
// QUÉ VA AQUÍ
//   - Pagina<T>: items, total, skip, limit (espejo del backend; si schema.d.ts ya lo define,
//     reexpórtalo).
//   - Un tipo PaginacionParams (skip, limit).
//   - Una función que convierte un objeto de filtros en HttpParams omitiendo valores vacíos, y
//     que serializa fechas en ISO.
//   - Una función que convierte página y tamaño de PrimeNG (first, rows) en skip y limit.
//
// CÓMO CONSTRUIRLO (en este orden)
//   1. Escribe los tipos.
//   2. Escribe la conversión a HttpParams.
//   3. Escribe la conversión desde p-table.
//
// NO VA AQUÍ
//   - Reglas de una entidad concreta.
//
// REFERENCIAS
//   Backend: core/paginacion.py · PT §14
// ===============================================================================================

// Marca el archivo como módulo de TypeScript. Bórralo cuando agregues tu primer import o export.
export {};
