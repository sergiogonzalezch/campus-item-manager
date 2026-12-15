# ================================================================================================
# FILE: app/modules/loans/service.py
# LAYER: Service   ·   PHASE: 1
#   (changes in: F5 (real operator), F6 (transaction, idempotency, audit))
# ------------------------------------------------------------------------------------------------
# PURPOSE
#   The heart of the system: checkout and return. All the HOR logic for loans lives here.
#
# WHAT GOES HERE
#   - create(data, operator_id) -> Loan. Order of checks, all of them BEFORE storing anything:
#       1) the borrower exists (404) and is active (RN-02);  2) the location exists (404);
#       3) all items exist (404);
#       4) all are lendable (RN-05) and none has a pending checkout (RN-04) -> if any fails,
#       ConflictError with the affected items (409);
#       5) build the loan, its loan items with checkout condition, the loan_number and the
#       checkout event; 6) store everything together (RN-17).
#   - return_items(loan_id, data, operator_id): load the loan (404); every loan item must belong
#     to it (RN-06) and be pending (RN-07);
#       record date, condition and notes; update the item's condition and move it to review if it
#       came back damaged (RN-11);
#       create a return event; recalculate the status: partial or closed (RN-08, RN-09). Never
#       changes checkout_condition (RN-30).
#   - get(id) and list(filters, pagination).
#   - The operator arrives as a parameter (RN-18): this service does not know where it comes from.
#
# HOW TO BUILD IT (in this order)
#   1. Write get and list.
#   2. Write create: first only the checks, then the construction.
#   3. Write return_items: first the checks, then the changes.
#   4. Sketch every method on paper before writing it and compare it with diagrams FL-2 and FL-3.
#
# WHAT DOES NOT GO HERE
#   - Importing FastAPI or HTTPException.
#   - SQL queries.
#   - Computing report indicators (they belong in the reports module).
#
# REFERENCES
#   PT §9.2, §9.3, §10 (RN-02 to RN-11, RN-16, RN-17, RN-18, RN-30) · Workbook S6 L4
# ================================================================================================
