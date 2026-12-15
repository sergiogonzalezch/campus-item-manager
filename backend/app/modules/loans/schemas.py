# ================================================================================================
# FILE: app/modules/loans/schemas.py
# LAYER: Schema   ·   PHASE: 1
# ------------------------------------------------------------------------------------------------
# PURPOSE
#   Checkout and return contracts (PT §14.1 and §14.2).
#
# WHAT GOES HERE
#   - LoanBase: borrower_id, location_id, optional due_at.
#   - LoanCreate(Base): adds items (list of LoanItemCreate: item_id and checkout_condition). At
#     least one and no duplicates (RN-03).
#   - There is no LoanUpdate: loans have no PATCH.
#   - ReturnCreate: items (list of ReturnItemCreate: loan_item_id, return_condition, optional
#     return_notes up to 500).
#   - LoanInDB(Base): adds id, loan_number, status, loaned_at and closed_at.
#   - LoanResponse(InDB): adds items (LoanItemResponse) and the computed pending_count and
#     is_overdue. See diagram CL-8.
#   - F2: LoanPage.
#   - There is no checkout notes field (PT §14.1). The server decides loan_number, effective date
#     and operator.
#
# HOW TO BUILD IT (in this order)
#   1. Define the input schemas with validators.
#   2. Define the response with computed fields.
#   3. A damaged condition is not accepted in an ordinary checkout.
#
# WHAT DOES NOT GO HERE
#   - Rules that query data (existence, availability).
#
# REFERENCES
#   Workbook S5 L2, L3 and L4, S6 L5 · PT §14.1, §14.2 · RN-03
# ================================================================================================
