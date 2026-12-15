// ===============================================================================================
// FILE: frontend/src/app/features/loans/loans.api.ts
// LAYER: Feature · HTTP service   ·   PHASE: 6
// -----------------------------------------------------------------------------------------------
// PURPOSE
//   Loan HTTP calls.
//
// WHAT GOES HERE
//   - list(filters, pagination), get(id), create(data, idempotencyKey) and
//     returnItems(id, data).
//
// HOW TO BUILD IT (in this order)
//   1. Write the reads, then create and returnItems.
//   2. In create, generate the idempotency key once per submit attempt (crypto.randomUUID)
//      and send it in the Idempotency-Key header.
//
// WHAT DOES NOT GO HERE
//   - Availability rules (they belong to the server).
//
// REFERENCES
//   Backend: SQ-1 and SQ-5
// ===============================================================================================

// Marks the file as a TypeScript module. Delete it when you add your first import or export.
export {};
