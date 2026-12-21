// ===============================================================================================
// FILE: frontend/src/app/features/loans/pages/new-loan.page.ts
// LAYER: Feature · Page   ·   PHASE: 6
// -----------------------------------------------------------------------------------------------
// PURPOSE
//   Step-by-step checkout flow: borrower and location, item selection, summary and
//   confirmation.
//
// WHAT GOES HERE
//   - mat-stepper (linear) with three steps.
//   - Item selection with the item-selector component.
//   - On confirm: disable the button and submit with an idempotency key.
//   - If the backend answers 409: show the conflicting items and let the user fix them
//     without losing the draft.
//
// HOW TO BUILD IT (in this order)
//   1. Write the steps without submitting.
//   2. Wire create.
//   3. Handle the 409.
//
// WHAT DOES NOT GO HERE
//   - Availability rules.
//
// REFERENCES
//   Backend: FL-2 and SQ-5
// ===============================================================================================

// Marks the file as a TypeScript module. Delete it when you add your first import or export.
export {};
