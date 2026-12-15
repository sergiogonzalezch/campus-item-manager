# ================================================================================================
# FILE: app/modules/people/models.py
# LAYER: Model   ·   PHASE: 1  (changes in: F4 (SQLAlchemy base class))
# ------------------------------------------------------------------------------------------------
# PURPOSE
#   A person's identity. Shared by borrowers (F1) and users (F5).
#
# WHAT GOES HERE
#   - Person: id, given_names, first_surname, second_surname (optional), institutional_email
#     (optional).
#   - A computed full_name property, for display only.
#
# HOW TO BUILD IT (in this order)
#   1. Define the dataclass.
#   2. Do not add borrower or user fields here.
#
# WHAT DOES NOT GO HERE
#   - institutional_id, role or password (they belong to other modules).
#
# REFERENCES
#   PT §6 and §7 (PERSONA)
# ================================================================================================
