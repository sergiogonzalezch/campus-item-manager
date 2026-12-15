# ================================================================================================
# FILE: app/modules/borrowers/service.py
# LAYER: Service   ·   PHASE: 1
# ------------------------------------------------------------------------------------------------
# PURPOSE
#   Borrower rules.
#
# WHAT GOES HERE
#   - create(data): creates the Person with PersonService and then the Borrower. Duplicate
#     institutional_id -> DuplicateError (F2: 409).
#   - get(id) -> NotFoundError. list(filters, pagination).
#   - update(id, data): only what was sent; if it carries person data, delegate to PersonService.
#   - Deactivate through update(active=False). Never deleted (RN-20).
#   - An inactive borrower cannot receive loans (RN-02): the loan service performs that check
#     using get().
#
# HOW TO BUILD IT (in this order)
#   1. Write get and list.
#   2. Write create with its two steps.
#   3. Write update and the deactivation.
#
# WHAT DOES NOT GO HERE
#   - Importing FastAPI.
#   - Knowing how the data is stored.
#
# REFERENCES
#   RN-02 · Workbook S6 L3 and L4
# ================================================================================================
