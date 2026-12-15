// ===============================================================================================
// ARCHIVO: frontend/src/app/app.routes.ts
// CAPA: Arranque · Rutas   ·   FASE: 2  (cambia en: Cada fase agrega una línea)
// -----------------------------------------------------------------------------------------------
// FUNCIÓN
//   Mapa de rutas de primer nivel. Cada feature aporta sus propias rutas con carga diferida.
//
// QUÉ VA AQUÍ
//   - Ruta raíz con el componente Shell (layout) y las rutas hijas.
//   - Una entrada por feature: loadChildren: () =>
//     import('./features/<nombre>/<nombre>.routes').then(m => m.RUTAS).
//   - Redirección de '' a la pantalla de inicio de la fase.
//   - Ruta comodín '**' hacia una página 404.
//   - F5: login fuera del shell; el resto con canActivate: [authGuard]; administración con
//     roleGuard.
//
// CÓMO CONSTRUIRLO (en este orden)
//   1. Define el shell con las rutas de catálogos.
//   2. Agrega una línea por feature según avance cada fase.
//
// NO VA AQUÍ
//   - Imports directos de páginas de las features (rompen la carga diferida).
//
// REFERENCIAS
//   Angular: Routing y lazy loading
// ===============================================================================================

// Marca el archivo como módulo de TypeScript. Bórralo cuando agregues tu primer import o export.
export {};
