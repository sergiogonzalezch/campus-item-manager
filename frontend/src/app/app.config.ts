// ===============================================================================================
// ARCHIVO: frontend/src/app/app.config.ts
// CAPA: Arranque · Proveedores globales   ·   FASE: 2  (cambia en: F5 (interceptor de credenciales))
// -----------------------------------------------------------------------------------------------
// FUNCIÓN
//   Registrar los servicios globales de la aplicación en un solo lugar.
//
// QUÉ VA AQUÍ
//   - provideBrowserGlobalErrorListeners() (ya viene en el proyecto base).
//   - provideRouter(routes) con withComponentInputBinding() para recibir parámetros de ruta como
//     inputs.
//   - provideHttpClient(withInterceptors([...])): en F2 el interceptor de errores; en F5 el de
//     credenciales.
//   - providePrimeNG con el tema Aura, el selector de modo oscuro '.app-dark' y las capas de CSS
//     'tailwind-base, primeng, tailwind-utilities' (deben coincidir con styles.css).
//   - provideAnimationsAsync no se usa: Angular 22 trae animaciones nativas.
//   - MessageService y ConfirmationService de PrimeNG como proveedores.
//
// CÓMO CONSTRUIRLO (en este orden)
//   1. Copia la configuración base que dejó el CLI.
//   2. Agrega el router, luego HttpClient con interceptores, luego PrimeNG.
//
// NO VA AQUÍ
//   - Lógica de negocio.
//   - URLs de la API (van en src/environments/environment.ts).
//
// REFERENCIAS
//   PrimeNG: Installation y Tailwind · docs de Angular: provideHttpClient
// ===============================================================================================

// Marca el archivo como módulo de TypeScript. Bórralo cuando agregues tu primer import o export.
export {};
