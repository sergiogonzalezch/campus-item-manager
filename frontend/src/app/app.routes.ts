// ===============================================================================================
// FILE: frontend/src/app/app.routes.ts
// LAYER: Bootstrap · Routes   ·   PHASE: 2  (changes in: every phase adds one line)
// -----------------------------------------------------------------------------------------------
// PURPOSE
//   Top-level route map. Each feature contributes its own lazy-loaded routes.
//
// WHAT GOES HERE
//   - Root route with the Shell component (layout) and the child routes.
//   - One entry per feature: loadChildren: () =>
//     import('./features/<name>/<name>.routes').then(m => m.ROUTES).
//   - Redirect from '' to the phase's home screen.
//   - Wildcard route '**' to a 404 page.
//   - F5: login outside the shell; everything else with canActivate: [authGuard];
//     administration with roleGuard.
//
// HOW TO BUILD IT (in this order)
//   1. Define the shell with the catalog routes.
//   2. Add one line per feature as each phase progresses.
//
// WHAT DOES NOT GO HERE
//   - Direct imports of feature pages (they break lazy loading).
//
// REFERENCES
//   Angular: Routing and lazy loading
// ===============================================================================================

// Marks the file as a TypeScript module. Delete it when you add your first import or export.
export {};
