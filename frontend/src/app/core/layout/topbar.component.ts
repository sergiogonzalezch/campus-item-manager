/**
 * Top bar: menu toggle and dark mode. The theme is the '.app-dark' class on <html>, which
 * switches color-scheme in material-theme.scss; the choice is kept in localStorage. F5 adds the
 * user menu.
 */
import { DOCUMENT } from '@angular/common';
import { Component, effect, inject, output, signal } from '@angular/core';
import { MatButtonModule } from '@angular/material/button';
import { MatIconModule } from '@angular/material/icon';

const THEME_KEY = 'cim.theme';
const DARK_CLASS = 'app-dark';

@Component({
  selector: 'app-topbar',
  imports: [MatButtonModule, MatIconModule],
  host: { class: 'block border-0 border-b border-solid border-outline-variant' },
  template: `
    <header class="flex items-center justify-between px-4 py-2">
      <button matIconButton aria-label="Mostrar u ocultar el menú" (click)="toggleSidebar.emit()">
        <mat-icon>menu</mat-icon>
      </button>
      <button
        matIconButton
        [attr.aria-label]="dark() ? 'Usar tema claro' : 'Usar tema oscuro'"
        (click)="dark.update((value) => !value)"
      >
        <mat-icon>{{ dark() ? 'light_mode' : 'dark_mode' }}</mat-icon>
      </button>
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
