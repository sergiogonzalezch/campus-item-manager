/** 404 inside the shell: any URL without a route ends here. */
import { Component } from '@angular/core';
import { MatButtonModule } from '@angular/material/button';
import { MatIconModule } from '@angular/material/icon';
import { RouterLink } from '@angular/router';

@Component({
  selector: 'app-not-found-page',
  imports: [RouterLink, MatButtonModule, MatIconModule],
  template: `
    <section class="mx-auto mt-16 flex max-w-md flex-col items-center gap-4 text-center">
      <mat-icon class="size-12! text-5xl! text-on-surface-variant" aria-hidden="true"
        >explore</mat-icon
      >
      <h1 class="m-0 text-2xl font-semibold">Página no encontrada</h1>
      <p class="m-0 text-on-surface-variant">La dirección no existe o cambió de lugar.</p>
      <a matButton="filled" routerLink="/">
        <mat-icon>home</mat-icon>
        Ir al inicio
      </a>
    </section>
  `,
})
export class NotFoundPage {}
