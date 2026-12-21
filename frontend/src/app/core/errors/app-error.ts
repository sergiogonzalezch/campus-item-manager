/**
 * The error the UI understands, built from any failed HTTP call (backend: core/error_handlers.py,
 * PT §14). Three shapes arrive:
 *
 * - Domain and HTTP errors: {detail, error_code, status_code, correlation_id, details?}.
 * - Validation errors (422 of FastAPI): {detail: [{loc, msg, type}], correlation_id}.
 * - No response at all (status 0): the network or the server is down.
 */
import { HttpErrorResponse } from '@angular/common/http';

import type { components } from '../../api/schema';

type ErrorBody = components['schemas']['ErrorBody'];
type ValidationErrorBody = components['schemas']['ValidationErrorBody'];

export interface FieldError {
  /** Field path without its location: "person.given_names", "limit". */
  field: string;
  message: string;
}

/**
 * A class (not a plain object) so that it is a real Error: Angular's resources keep an Error as
 * it is, but wrap any other thrown value, and `instanceof AppError` works everywhere.
 */
export class AppError extends Error {
  constructor(
    readonly status: number,
    /** Stable code to branch on: NOT_FOUND, CONFLICT, DUPLICATE, VALIDATION_ERROR, NETWORK_ERROR… */
    readonly code: string,
    /** Spanish, ready to show. */
    message: string,
    readonly correlationId: string | null,
    readonly details?: Record<string, unknown>,
    readonly fieldErrors?: FieldError[],
  ) {
    super(message);
    this.name = 'AppError';
  }
}

const REQUEST_ID_HEADER = 'X-Request-ID';

// Pydantic writes English messages; the common ones are shown in Spanish.
const VALIDATION_MESSAGES: Record<string, string> = {
  missing: 'Es obligatorio',
  extra_forbidden: 'No es un campo permitido',
  string_too_short: 'Es demasiado corto',
  string_too_long: 'Es demasiado largo',
  string_pattern_mismatch: 'No tiene el formato esperado',
  int_parsing: 'Debe ser un número entero',
  bool_parsing: 'Debe ser verdadero o falso',
  enum: 'No es una opción válida',
  less_than_equal: 'Es mayor que el máximo permitido',
  greater_than_equal: 'Es menor que el mínimo permitido',
  greater_than: 'Es menor que el mínimo permitido',
  timezone_aware: 'La fecha debe incluir zona horaria',
};

export function toAppError(error: HttpErrorResponse): AppError {
  const headerId = error.headers?.get(REQUEST_ID_HEADER) ?? null;

  if (error.status === 0) {
    return new AppError(
      0,
      'NETWORK_ERROR',
      'No hay conexión con el servidor. Revisa tu red e intenta de nuevo.',
      null,
    );
  }

  const body: unknown = error.error;
  if (isValidationBody(body)) {
    return new AppError(
      error.status,
      'VALIDATION_ERROR',
      'Hay datos inválidos. Revisa los campos marcados.',
      body.correlation_id ?? headerId,
      undefined,
      body.detail.map(toFieldError),
    );
  }
  if (isErrorBody(body)) {
    return new AppError(
      error.status,
      body.error_code,
      body.detail,
      body.correlation_id ?? headerId,
      body.details ?? undefined,
    );
  }
  // Not our format: a proxy or gateway answered (the API is down or unreachable).
  const message =
    error.status >= 500
      ? 'El servidor no está disponible en este momento. Intenta de nuevo en unos minutos.'
      : 'El servidor respondió con un error inesperado. Intenta de nuevo.';
  return new AppError(error.status, 'HTTP_ERROR', message, headerId);
}

function isErrorBody(body: unknown): body is ErrorBody {
  return (
    typeof body === 'object' &&
    body !== null &&
    typeof (body as ErrorBody).detail === 'string' &&
    typeof (body as ErrorBody).error_code === 'string'
  );
}

function isValidationBody(body: unknown): body is ValidationErrorBody {
  return (
    typeof body === 'object' && body !== null && Array.isArray((body as ValidationErrorBody).detail)
  );
}

function toFieldError(item: Record<string, unknown>): FieldError {
  const loc = Array.isArray(item['loc']) ? (item['loc'] as unknown[]) : [];
  // The first element says where the value came from (body, query, path): not useful to people.
  const field = loc.slice(1).join('.') || String(loc[0] ?? '');
  const type = String(item['type'] ?? '');
  const raw = String(item['msg'] ?? '');
  // Our own validators already write Spanish: "Value error, No puede ser nulo…".
  const message = VALIDATION_MESSAGES[type] ?? raw.replace(/^Value error, /, '');
  return { field, message };
}
