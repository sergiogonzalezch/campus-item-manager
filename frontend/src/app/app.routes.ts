/**
 * Top-level route map. Each feature contributes its own lazy-loaded routes: a new screen is one
 * line here and one entry in the sidebar. F5 puts the login outside the shell and guards the rest.
 */
import { Routes } from '@angular/router';

import { ShellComponent } from './core/layout/shell.component';

export const routes: Routes = [
  {
    path: '',
    component: ShellComponent,
    children: [
      { path: '', pathMatch: 'full', redirectTo: 'catalogs' },
      {
        path: 'catalogs',
        loadChildren: () => import('./features/catalogs/catalogs.routes').then((m) => m.ROUTES),
      },
      {
        path: '**',
        title: 'Página no encontrada',
        loadComponent: () => import('./core/layout/not-found.page').then((m) => m.NotFoundPage),
      },
    ],
  },
];
