# ================================================================================================
# FILE: app/modules/loans/models.py
# LAYER: Model   ·   PHASE: 1  (changes in: F4 (SQLAlchemy base class))
# ------------------------------------------------------------------------------------------------
# PURPOSE
#   The loan and its parts. This is where the domain's own behavior lives.
#
# WHAT GOES HERE
#   - Loan: id, loan_number, borrower_id, location_id, status, loaned_at, due_at (optional),
#     closed_at (optional), items (list of LoanItem).
#   - LoanItem: id, item_id, checked_out_at, checkout_condition, returned_at, return_condition,
#     return_notes, return_event_id.
#   - LoanEvent: id, loan_id, user_id, type (LoanEventType), occurred_at.
#   - Domain methods (PT §8): Loan.has_pending(), Loan.recalculate_status(),
#     LoanItem.is_pending(), LoanItem.register_return(...).
#
# HOW TO BUILD IT (in this order)
#   1. Define the three dataclasses.
#   2. Write the domain methods without data access.
#   3. register_return cannot run twice (RN-07) nor produce a date earlier than the checkout
#      (RN-16).
#
# WHAT DOES NOT GO HERE
#   - Item availability (it queries another module).
#   - FastAPI imports.
#
# REFERENCES
#   PT §6, §7, §8, §9.1 · RN-07, RN-09, RN-16
# ================================================================================================
