// ===============================================================================================
// FILE: frontend/src/app/shared/pipes/institutional-date.pipe.ts
// LAYER: Shared · Pipe   ·   PHASE: 3
// -----------------------------------------------------------------------------------------------
// PURPOSE
//   Show the backend's UTC dates in the institutional time zone.
//
// WHAT GOES HERE
//   - Receives an ISO string in UTC and returns the text in America/Mexico_City
//     (Intl.DateTimeFormat).
//   - Handles null with a dash.
//
// HOW TO BUILD IT (in this order)
//   1. Write the pipe with Intl, without date libraries.
//
// WHAT DOES NOT GO HERE
//   - Converting day filters to UTC (the backend does that).
//
// REFERENCES
//   Backend: core/clock.py · PT §7.1
// ===============================================================================================

// Marks the file as a TypeScript module. Delete it when you add your first import or export.
export {};
