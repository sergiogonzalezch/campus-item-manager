/**
 * The single entry point for toasts. Pages call it; nobody calls MatSnackBar directly.
 * An error toast always carries its correlation ID, so a person can report it (rule 5).
 *
 * The snack bar shows one toast at a time: a new one replaces the one on screen.
 */
import { Injectable, inject } from '@angular/core';
import { MatSnackBar } from '@angular/material/snack-bar';

import { AppError } from './app-error';
import { ToastComponent, ToastData } from './toast.component';

const TITLES: Record<number, string> = {
  0: 'Sin conexión',
  404: 'No encontrado',
  409: 'No se pudo completar',
  422: 'Revisa los datos',
};

type Severity = 'success' | 'warn' | 'error';

@Injectable({ providedIn: 'root' })
export class NotifierService {
  private readonly snackBar = inject(MatSnackBar);

  success(message: string): void {
    this.show('success', { summary: 'Listo', detail: message }, 4000);
  }

  warn(message: string): void {
    this.show('warn', { summary: 'Atención', detail: message }, 6000);
  }

  error(error: AppError): void {
    const fields = (error.fieldErrors ?? []).map((f) => `${f.field}: ${f.message}`);
    this.show(
      'error',
      {
        summary: TITLES[error.status] ?? (error.status >= 500 ? 'Error del servidor' : 'Error'),
        detail: [error.message, ...fields].join('\n'),
        correlationId: error.correlationId,
      },
      10000,
    );
  }

  private show(severity: Severity, data: ToastData, duration: number): void {
    this.snackBar.openFromComponent(ToastComponent, {
      data,
      duration,
      horizontalPosition: 'end',
      verticalPosition: 'top',
      panelClass: `app-toast-${severity}`,
      politeness: severity === 'error' ? 'assertive' : 'polite',
    });
  }
}
