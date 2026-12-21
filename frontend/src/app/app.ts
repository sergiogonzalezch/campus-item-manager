/**
 * Root component: the active route plus the toast outlet, so notifications also work outside
 * the shell (the login screen in F5). Every toast of the app goes through NotifierService.
 */
import { Component } from '@angular/core';
import { RouterOutlet } from '@angular/router';
import { ToastModule } from 'primeng/toast';

@Component({
  selector: 'app-root',
  imports: [RouterOutlet, ToastModule],
  template: `
    <p-toast position="top-right">
      <ng-template #message let-message>
        <div class="flex flex-col gap-1">
          <span class="font-semibold">{{ message.summary }}</span>
          <span class="whitespace-pre-line text-sm">{{ message.detail }}</span>
          @if (message.data?.correlationId; as id) {
            <span class="font-mono text-xs opacity-70">ID: {{ id }}</span>
          }
        </div>
      </ng-template>
    </p-toast>
    <router-outlet />
  `,
})
export class App {}
