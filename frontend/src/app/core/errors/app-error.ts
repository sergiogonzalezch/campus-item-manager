// ===============================================================================================
// FILE: frontend/src/app/core/errors/app-error.ts
// LAYER: Core · Errors   ·   PHASE: 2
// -----------------------------------------------------------------------------------------------
// PURPOSE
//   Model of the error the UI understands.
//
// WHAT GOES HERE
//   - AppError interface: status, message, code, correlationId and optional details (for
//     example, ids of conflicting items).
//   - A function that builds an AppError from HttpErrorResponse, reading the backend format:
//     detail, error_code, status_code and correlation_id.
//   - No-response case (network down) with its own message.
//
// HOW TO BUILD IT (in this order)
//   1. Define the interface.
//   2. Write the conversion function with its three cases: backend error, 422 validation
//      error and network error.
//
// WHAT DOES NOT GO HERE
//   - Showing notifications (the notifier does that).
//
// REFERENCES
//   Backend: core/error_handlers.py and PT §14
// ===============================================================================================

// Marks the file as a TypeScript module. Delete it when you add your first import or export.
export {};
