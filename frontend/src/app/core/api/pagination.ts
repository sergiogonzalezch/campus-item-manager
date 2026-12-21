// ===============================================================================================
// FILE: frontend/src/app/core/api/pagination.ts
// LAYER: Core · API   ·   PHASE: 3
// -----------------------------------------------------------------------------------------------
// PURPOSE
//   Pagination and filter types and helpers shared by every list.
//
// WHAT GOES HERE
//   - Page<T>: items, total, skip, limit (mirror of the backend; if schema.d.ts already
//     defines it, re-export it).
//   - A PaginationParams type (skip, limit).
//   - A function that turns a filters object into HttpParams, skipping empty values and
//     serializing dates as ISO.
//   - A function that turns mat-paginator's PageEvent (pageIndex, pageSize) into skip and limit.
//
// HOW TO BUILD IT (in this order)
//   1. Write the types.
//   2. Write the HttpParams conversion.
//   3. Write the conversion from mat-paginator.
//
// WHAT DOES NOT GO HERE
//   - Rules of a concrete entity.
//
// REFERENCES
//   Backend: core/pagination.py · PT §14
// ===============================================================================================

// Marks the file as a TypeScript module. Delete it when you add your first import or export.
export {};
