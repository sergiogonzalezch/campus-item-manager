/** Navigation menu. Each phase adds one entry; F5 filters them by the session role. */
import { Component, input } from '@angular/core';
import { MatIconModule } from '@angular/material/icon';
import { RouterLink, RouterLinkActive } from '@angular/router';

interface NavEntry {
  label: string;
  route: string;
  /** Material Symbols name. */
  icon: string;
}

const NAV_ENTRIES: readonly NavEntry[] = [
  { label: 'Catálogos', route: '/catalogs', icon: 'list_alt' },
];

@Component({
  selector: 'app-sidebar',
  imports: [RouterLink, RouterLinkActive, MatIconModule],
  host: { class: 'shrink-0 border-0 border-r border-solid border-outline-variant' },
  template: `
    <nav
      class="flex h-full flex-col gap-1 p-3"
      [class.w-60]="!collapsed()"
      aria-label="Menú principal"
    >
      <span class="mb-4 px-3 text-lg font-semibold" [class.sr-only]="collapsed()"
        >Campus Item Manager</span
      >
      @for (entry of entries; track entry.route) {
        <a
          [routerLink]="entry.route"
          routerLinkActive="bg-secondary-container text-on-secondary-container"
          class="flex items-center gap-3 rounded-full px-3 py-2 text-inherit no-underline hover:bg-surface-container-high"
          [attr.title]="collapsed() ? entry.label : null"
        >
          <mat-icon aria-hidden="true">{{ entry.icon }}</mat-icon>
          <span [class.sr-only]="collapsed()">{{ entry.label }}</span>
        </a>
      }
    </nav>
  `,
})
export class SidebarComponent {
  readonly collapsed = input(false);
  protected readonly entries = NAV_ENTRIES;
}
