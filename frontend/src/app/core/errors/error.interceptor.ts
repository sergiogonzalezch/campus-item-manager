// ===============================================================================================
// FILE: frontend/src/app/core/errors/error.interceptor.ts
// LAYER: Core · Interceptor (equivalent to middleware)   ·   PHASE: 2  (changes in: F5 (401))
// -----------------------------------------------------------------------------------------------
// PURPOSE
//   Intercept every error response and turn it into an AppError.
//
// WHAT GOES HERE
//   - An HttpInterceptorFn that catches errors with catchError, converts them with
//     app-error.ts and rethrows them.
//   - Shows a notification through the notifier only for unexpected errors (500, network);
//     each screen handles its own 4xx.
//   - F5: a 401 leads to the login screen.
//
// HOW TO BUILD IT (in this order)
//   1. Write the interceptor without notifications.
//   2. Add the notifier.
//   3. In F5 add the 401.
//
// WHAT DOES NOT GO HERE
//   - Business rules.
//   - Automatic retries of write operations (they could duplicate).
//
// REFERENCES
//   Angular: functional interceptors
// ===============================================================================================

// Marks the file as a TypeScript module. Delete it when you add your first import or export.
export {};
