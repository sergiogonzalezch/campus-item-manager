/** 404 inside the shell: any URL without a route ends here. */
import { Component } from '@angular/core';
import { RouterLink } from '@angular/router';
import { ButtonModule } from 'primeng/button';

@Component({
  selector: 'app-not-found-page',
  imports: [RouterLink, ButtonModule],
  template: `
    <section class="mx-auto mt-16 flex max-w-md flex-col items-center gap-4 text-center">
      <i class="pi pi-compass text-5xl text-surface-400" aria-hidden="true"></i>
      <h1 class="text-2xl font-semibold">Página no encontrada</h1>
      <p class="text-surface-500">La dirección no existe o cambió de lugar.</p>
      <p-button label="Ir al inicio" icon="pi pi-home" routerLink="/" />
    </section>
  `,
})
export class NotFoundPage {}
