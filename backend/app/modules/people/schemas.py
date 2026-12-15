# ================================================================================================
# FILE: app/modules/people/schemas.py
# LAYER: Schema   ·   PHASE: 1
# ------------------------------------------------------------------------------------------------
# PURPOSE
#   Person data contracts, reused inside borrowers and users.
#
# WHAT GOES HERE
#   - PersonBase: given_names and first_surname required; second_surname and
#     institutional_email optional, with max lengths and email format.
#   - PersonCreate(PersonBase): no extra fields.
#   - PersonUpdate: the same fields, all optional.
#   - PersonInDB(PersonBase): adds id.
#   - PersonResponse(PersonInDB): adds the computed full_name. See diagram CL-5.
#
# HOW TO BUILD IT (in this order)
#   1. Define the schemas with Field and extra='forbid'.
#   2. Strip whitespace through the model configuration.
#
# WHAT DOES NOT GO HERE
#   - Borrower fields.
#
# REFERENCES
#   Workbook S5 L2 and L3 · PT §7.1
# ================================================================================================
