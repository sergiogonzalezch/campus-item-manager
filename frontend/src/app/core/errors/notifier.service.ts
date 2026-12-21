/**
 * The single entry point for toasts. Pages call it; nobody calls MessageService directly.
 * An error toast always carries its correlation ID, so a person can report it (rule 5).
 */
import { Injectable, inject } from '@angular/core';
import { MessageService } from 'primeng/api';

import { AppError } from './app-error';

const TITLES: Record<number, string> = {
  0: 'Sin conexión',
  404: 'No encontrado',
  409: 'No se pudo completar',
  422: 'Revisa los datos',
};

@Injectable({ providedIn: 'root' })
export class NotifierService {
  private readonly messages = inject(MessageService);

  success(message: string): void {
    this.messages.add({ severity: 'success', summary: 'Listo', detail: message, life: 4000 });
  }

  warn(message: string): void {
    this.messages.add({ severity: 'warn', summary: 'Atención', detail: message, life: 6000 });
  }

  error(error: AppError): void {
    const fields = (error.fieldErrors ?? []).map((f) => `${f.field}: ${f.message}`);
    this.messages.add({
      severity: 'error',
      summary: TITLES[error.status] ?? (error.status >= 500 ? 'Error del servidor' : 'Error'),
      detail: [error.message, ...fields].join('\n'),
      data: { correlationId: error.correlationId },
      life: 10000,
    });
  }
}
