// ===============================================================================================
// FILE: frontend/src/app/app.config.ts
// LAYER: Bootstrap · Global providers   ·   PHASE: 2  (changes in: F5 (credentials interceptor))
// -----------------------------------------------------------------------------------------------
// PURPOSE
//   Register the application's global services in a single place.
//
// WHAT GOES HERE
//   - provideBrowserGlobalErrorListeners() (already in the base project).
//   - provideRouter(routes) with withComponentInputBinding() to receive route params as
//     inputs.
//   - provideHttpClient(withInterceptors([...])): the error interceptor in F2; the
//     credentials interceptor in F5.
//   - providePrimeNG with the Aura theme, the '.app-dark' dark-mode selector and the CSS
//     layers 'tailwind-base, primeng, tailwind-utilities' (they must match styles.css).
//   - provideAnimationsAsync is not used: Angular 22 ships native animations.
//   - PrimeNG's MessageService and ConfirmationService as providers.
//
// HOW TO BUILD IT (in this order)
//   1. Copy the base configuration left by the CLI.
//   2. Add the router, then HttpClient with interceptors, then PrimeNG.
//
// WHAT DOES NOT GO HERE
//   - Business logic.
//   - API URLs (they go in src/environments/environment.ts).
//
// REFERENCES
//   PrimeNG: Installation and Tailwind · Angular docs: provideHttpClient
// ===============================================================================================

// Marks the file as a TypeScript module. Delete it when you add your first import or export.
export {};
