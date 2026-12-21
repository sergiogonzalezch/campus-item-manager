/** Navigation menu. Each phase adds one entry; F5 filters them by the session role. */
import { Component, input } from '@angular/core';
import { RouterLink, RouterLinkActive } from '@angular/router';

interface NavEntry {
  label: string;
  route: string;
  /** primeicons class. */
  icon: string;
}

const NAV_ENTRIES: readonly NavEntry[] = [
  { label: 'Catálogos', route: '/catalogs', icon: 'pi pi-list' },
];

@Component({
  selector: 'app-sidebar',
  imports: [RouterLink, RouterLinkActive],
  host: { class: 'shrink-0 border-r border-surface-200 dark:border-surface-700' },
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
          routerLinkActive="bg-primary-50 text-primary-700 dark:bg-primary-900/40 dark:text-primary-200"
          class="flex items-center gap-3 rounded-md px-3 py-2 text-inherit no-underline hover:bg-surface-100 dark:hover:bg-surface-800"
          [attr.title]="collapsed() ? entry.label : null"
        >
          <i [class]="entry.icon" aria-hidden="true"></i>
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
