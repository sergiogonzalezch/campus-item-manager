/**
 * Content of a toast: title, text and, for errors, the correlation ID that a person reports.
 * Only NotifierService opens it.
 */
import { Component, inject } from '@angular/core';
import { MatButtonModule } from '@angular/material/button';
import { MatIconModule } from '@angular/material/icon';
import { MAT_SNACK_BAR_DATA, MatSnackBarRef } from '@angular/material/snack-bar';

export interface ToastData {
  summary: string;
  detail: string;
  correlationId?: string | null;
}

@Component({
  selector: 'app-toast',
  imports: [MatButtonModule, MatIconModule],
  template: `
    <div class="flex items-start gap-2">
      <div class="flex min-w-0 flex-1 flex-col gap-1">
        <span class="font-semibold">{{ data.summary }}</span>
        <span class="whitespace-pre-line text-sm">{{ data.detail }}</span>
        @if (data.correlationId; as id) {
          <span class="font-mono text-xs opacity-70">ID: {{ id }}</span>
        }
      </div>
      <button matIconButton aria-label="Cerrar aviso" (click)="ref.dismiss()">
        <mat-icon>close</mat-icon>
      </button>
    </div>
  `,
})
export class ToastComponent {
  protected readonly data = inject<ToastData>(MAT_SNACK_BAR_DATA);
  protected readonly ref = inject(MatSnackBarRef);
}
