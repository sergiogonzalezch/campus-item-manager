/**
 * Root component: only the active route. Toasts are Material snack bars that NotifierService
 * opens on the overlay, so they also work outside the shell (the login screen in F5).
 */
import { Component } from '@angular/core';
import { RouterOutlet } from '@angular/router';

@Component({
  selector: 'app-root',
  imports: [RouterOutlet],
  template: `<router-outlet />`,
})
export class App {}
