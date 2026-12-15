# ================================================================================================
# FILE: app/modules/loans/repository.py
# LAYER: Repository · Contract   ·   PHASE: 1
# ------------------------------------------------------------------------------------------------
# PURPOSE
#   Access contract for loans and loan events.
#
# WHAT GOES HERE
#   - Protocol with: get_with_items(id), list(filters, pagination) -> (items, total),
#     save(loan), next_loan_number(), record_event(event).
#   - has_pending_checkout(item_id) and items_with_pending_checkout(ids).
#   - F4: the unit of work is added; F6: save takes part in a transaction.
#
# HOW TO BUILD IT (in this order)
#   1. Write only the signatures.
#
# WHAT DOES NOT GO HERE
#   - Implementations.
#
# REFERENCES
#   PT §8 (PrestamoRepository) · Workbook S8 L7
# ================================================================================================
