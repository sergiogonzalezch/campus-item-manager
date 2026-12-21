/**
 * Top bar: menu toggle and dark mode. The theme is the '.app-dark' class on <html> (the
 * darkModeSelector of app.config.ts); the choice is kept in localStorage. F5 adds the user menu.
 */
import { DOCUMENT } from '@angular/common';
import { Component, effect, inject, output, signal } from '@angular/core';
import { ButtonModule } from 'primeng/button';

const THEME_KEY = 'cim.theme';
const DARK_CLASS = 'app-dark';

@Component({
  selector: 'app-topbar',
  imports: [ButtonModule],
  host: { class: 'border-b border-surface-200 dark:border-surface-700' },
  template: `
    <header class="flex items-center justify-between px-4 py-2">
      <p-button
        icon="pi pi-bars"
        [text]="true"
        [rounded]="true"
        ariaLabel="Mostrar u ocultar el menú"
        (onClick)="toggleSidebar.emit()"
      />
      <p-button
        [icon]="dark() ? 'pi pi-sun' : 'pi pi-moon'"
        [text]="true"
        [rounded]="true"
        [ariaLabel]="dark() ? 'Usar tema claro' : 'Usar tema oscuro'"
        (onClick)="dark.update((value) => !value)"
      />
    </header>
  `,
})
export class TopbarComponent {
  readonly toggleSidebar = output<void>();

  private readonly document = inject(DOCUMENT);
  protected readonly dark = signal(readStoredTheme() === 'dark');

  constructor() {
    effect(() => {
      const dark = this.dark();
      this.document.documentElement.classList.toggle(DARK_CLASS, dark);
      storeTheme(dark ? 'dark' : 'light');
    });
  }
}

// localStorage can throw (private mode, storage disabled): the theme is not worth an error.
function readStoredTheme(): string | null {
  try {
    return localStorage.getItem(THEME_KEY);
  } catch {
    return null;
  }
}

function storeTheme(theme: string): void {
  try {
    localStorage.setItem(THEME_KEY, theme);
  } catch {
    // ignored on purpose
  }
}
