// ===============================================================================================
// ARCHIVO: frontend/src/app/shared/pipes/fecha-institucional.pipe.ts
// CAPA: Compartido · Pipe   ·   FASE: 3
// -----------------------------------------------------------------------------------------------
// FUNCIÓN
//   Mostrar fechas UTC del backend en la zona horaria institucional.
//
// QUÉ VA AQUÍ
//   - Recibe un ISO en UTC y devuelve el texto en America/Mexico_City (Intl.DateTimeFormat).
//   - Maneja null con un guion.
//
// CÓMO CONSTRUIRLO (en este orden)
//   1. Escribe el pipe con Intl, sin bibliotecas de fechas.
//
// NO VA AQUÍ
//   - Conversión de filtros de día a UTC (lo hace el backend).
//
// REFERENCIAS
//   Backend: core/tiempo.py · PT §7.1
// ===============================================================================================

// Marca el archivo como módulo de TypeScript. Bórralo cuando agregues tu primer import o export.
export {};
