// ===============================================================================================
// ARCHIVO: frontend/src/app/features/prestamos/pages/prestamo-nuevo.page.ts
// CAPA: Feature · Página   ·   FASE: 6
// -----------------------------------------------------------------------------------------------
// FUNCIÓN
//   Flujo de entrega en pasos: prestatario y ubicación, selección de equipos, resumen y
//   confirmación.
//
// QUÉ VA AQUÍ
//   - p-stepper con tres pasos.
//   - Selección de equipos con el componente selector-articulos.
//   - Al confirmar: deshabilita el botón, envía con clave de idempotencia.
//   - Si el backend responde 409: muestra los artículos en conflicto y deja corregir sin perder
//     el borrador.
//
// CÓMO CONSTRUIRLO (en este orden)
//   1. Escribe los pasos sin enviar.
//   2. Conecta crear.
//   3. Maneja el 409.
//
// NO VA AQUÍ
//   - Reglas de disponibilidad.
//
// REFERENCIAS
//   Backend: FL-2 y SQ-5
// ===============================================================================================

// Marca el archivo como módulo de TypeScript. Bórralo cuando agregues tu primer import o export.
export {};
