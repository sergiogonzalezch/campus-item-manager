/**
 * Every failed HTTP call leaves here as an AppError (the frontend's counterpart of the backend
 * middleware). It only notifies what no screen can handle: no connection and 5xx. Each screen
 * decides how to show its own 4xx (next to a field, as a toast, as an empty state…).
 *
 * No automatic retries: repeating a write could duplicate it. F5 adds: a 401 goes to the login.
 */
import { HttpErrorResponse, HttpInterceptorFn } from '@angular/common/http';
import { inject } from '@angular/core';
import { catchError, throwError } from 'rxjs';

import { toAppError } from './app-error';
import { NotifierService } from './notifier.service';

export const errorInterceptor: HttpInterceptorFn = (request, next) => {
  const notifier = inject(NotifierService);
  return next(request).pipe(
    catchError((error: unknown) => {
      if (!(error instanceof HttpErrorResponse)) {
        return throwError(() => error);
      }
      const appError = toAppError(error);
      if (appError.status === 0 || appError.status >= 500) {
        notifier.error(appError);
      }
      return throwError(() => appError);
    }),
  );
};
