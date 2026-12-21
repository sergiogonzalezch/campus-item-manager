/** Routes of the catalogs feature (lazy-loaded from app.routes.ts). */
import { Routes } from '@angular/router';

export const ROUTES: Routes = [
  {
    path: '',
    title: 'Catálogos',
    loadComponent: () => import('./pages/catalogs.page').then((m) => m.CatalogsPage),
  },
];
