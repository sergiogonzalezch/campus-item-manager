# ================================================================================================
# FILE: app/modules/borrowers/models.py
# LAYER: Model   ·   PHASE: 1  (changes in: F4 (SQLAlchemy base class))
# ------------------------------------------------------------------------------------------------
# PURPOSE
#   The borrower: a person who receives items.
#
# WHAT GOES HERE
#   - Borrower: id, person_id, program_id (optional), type (BorrowerType), institutional_id
#     (text, unique), active.
#   - institutional_id is text, never a number (PT §7.1).
#
# HOW TO BUILD IT (in this order)
#   1. Define the dataclass with the fields above.
#   2. The borrower references the person through person_id; it does not copy it.
#
# WHAT DOES NOT GO HERE
#   - Names or email (they belong to Person).
#
# REFERENCES
#   PT §7, §7.1
# ================================================================================================
