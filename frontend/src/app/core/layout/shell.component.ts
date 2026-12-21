/** Common layout: sidebar, top bar and the content of the active route. No business data. */
import { Component, signal } from '@angular/core';
import { RouterOutlet } from '@angular/router';

import { SidebarComponent } from './sidebar.component';
import { TopbarComponent } from './topbar.component';

@Component({
  selector: 'app-shell',
  imports: [RouterOutlet, SidebarComponent, TopbarComponent],
  template: `
    <div class="flex h-full">
      <app-sidebar [collapsed]="collapsed()" />
      <div class="flex min-w-0 flex-1 flex-col">
        <app-topbar (toggleSidebar)="collapsed.update((value) => !value)" />
        <main class="flex-1 overflow-auto p-6">
          <router-outlet />
        </main>
      </div>
    </div>
  `,
})
export class ShellComponent {
  protected readonly collapsed = signal(false);
}
