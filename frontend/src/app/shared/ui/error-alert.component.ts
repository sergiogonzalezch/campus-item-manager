/**
 * Inline error of a screen that could not load its data: the message and the correlation ID
 * a person reports. The toast is NotifierService's job; this stays on the page.
 */
import { Component, input } from '@angular/core';
import { MatIconModule } from '@angular/material/icon';

import { AppError } from '../../core/errors/app-error';

@Component({
  selector: 'app-error-alert',
  imports: [MatIconModule],
  template: `
    <div
      role="alert"
      class="flex items-start gap-3 rounded-xl bg-error-container p-4 text-on-error-container"
    >
      <mat-icon aria-hidden="true">error</mat-icon>
      <div class="flex flex-col gap-1">
        <span>{{ error().message }}</span>
        @if (error().correlationId; as id) {
          <span class="font-mono text-xs opacity-70">ID: {{ id }}</span>
        }
      </div>
    </div>
  `,
})
export class ErrorAlertComponent {
  readonly error = input.required<AppError>();
}
