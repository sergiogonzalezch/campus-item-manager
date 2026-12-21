/** Standard page header: title, optional subtitle and a slot for the page's buttons. */
import { Component, input } from '@angular/core';

@Component({
  selector: 'app-page-header',
  template: `
    <header class="mb-6 flex flex-wrap items-start justify-between gap-4">
      <div>
        <h1 class="m-0 text-2xl font-semibold">{{ title() }}</h1>
        @if (subtitle(); as subtitle) {
          <p class="mb-0 mt-1 text-on-surface-variant">{{ subtitle }}</p>
        }
      </div>
      <div class="flex items-center gap-2">
        <ng-content />
      </div>
    </header>
  `,
})
export class PageHeaderComponent {
  readonly title = input.required<string>();
  readonly subtitle = input<string>();
}
