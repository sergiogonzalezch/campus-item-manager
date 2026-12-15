// ===============================================================================================
// ARCHIVO: frontend/src/app/features/prestatarios/pages/prestatarios-form.page.ts
// CAPA: Feature · Página   ·   FASE: 3
// -----------------------------------------------------------------------------------------------
// FUNCIÓN
//   Formulario de alta y edición de prestatarios.
//
// QUÉ VA AQUÍ
//   - Reactive Forms tipados con las mismas restricciones de longitud que el backend.
//   - Errores del servidor (409 duplicado, 422) se muestran junto al campo afectado.
//   - Botón de guardar deshabilitado mientras se envía.
//
// CÓMO CONSTRUIRLO (en este orden)
//   1. Escribe el formulario de alta.
//   2. Reutilízalo para edición cargando el registro.
//   3. Conecta los errores del backend a los campos.
//
// NO VA AQUÍ
//   - Validaciones que dependan de datos (unicidad): son del backend.
//
// REFERENCIAS
//   Backend: schemas.py (límites)
// ===============================================================================================

// Marca el archivo como módulo de TypeScript. Bórralo cuando agregues tu primer import o export.
export {};
