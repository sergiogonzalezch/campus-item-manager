// ===============================================================================================
// ARCHIVO: frontend/src/app/core/errors/error.interceptor.ts
// CAPA: Núcleo · Interceptor (equivale al middleware)   ·   FASE: 2  (cambia en: F5 (401))
// -----------------------------------------------------------------------------------------------
// FUNCIÓN
//   Interceptar todas las respuestas con error y convertirlas en AppError.
//
// QUÉ VA AQUÍ
//   - Un HttpInterceptorFn que atrapa errores con catchError, los convierte con app-error.ts y
//     los relanza.
//   - Muestra un aviso con el notificador solo para errores inesperados (500, red); los 4xx los
//     maneja cada pantalla.
//   - F5: un 401 lleva a la pantalla de inicio de sesión.
//
// CÓMO CONSTRUIRLO (en este orden)
//   1. Escribe el interceptor sin avisos.
//   2. Agrega el notificador.
//   3. En F5 agrega el 401.
//
// NO VA AQUÍ
//   - Reglas de negocio.
//   - Reintentos automáticos de operaciones que escriben (podrían duplicar).
//
// REFERENCIAS
//   Angular: interceptores funcionales
// ===============================================================================================

// Marca el archivo como módulo de TypeScript. Bórralo cuando agregues tu primer import o export.
export {};
