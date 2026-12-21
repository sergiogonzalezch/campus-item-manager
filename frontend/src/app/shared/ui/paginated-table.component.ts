// ===============================================================================================
// FILE: frontend/src/app/shared/ui/paginated-table.component.ts
// LAYER: Shared · UI   ·   PHASE: 3
// -----------------------------------------------------------------------------------------------
// PURPOSE
//   Reusable table with server-side pagination over mat-table + mat-paginator.
//
// WHAT GOES HERE
//   - Inputs: columns, items, total, loading. Output: pageChange({skip, limit}).
//   - Uses mat-table with mat-paginator (server-side: the page comes from the API); cell template projected by the consumer.
//   - States: loading, empty and with data.
//
// HOW TO BUILD IT (in this order)
//   1. Write the table with generic columns.
//   2. Connect the mat-paginator page event with pagination.ts.
//   3. Add the empty state.
//
// WHAT DOES NOT GO HERE
//   - Knowledge of borrowers, items or loans.
//
// REFERENCES
//   Angular Material: Table, Paginator
// ===============================================================================================

// Marks the file as a TypeScript module. Delete it when you add your first import or export.
export {};
