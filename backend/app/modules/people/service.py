# ================================================================================================
# FILE: app/modules/people/service.py
# LAYER: Service   ·   PHASE: 1
# ------------------------------------------------------------------------------------------------
# PURPOSE
#   Person rules used by other modules.
#
# WHAT GOES HERE
#   - create(data) -> Person.
#   - get(id) -> raises NotFoundError.
#   - update(id, data) with exclude_unset (only what was sent).
#   - Checks that the email is not used by another person (DuplicateError, F2).
#
# HOW TO BUILD IT (in this order)
#   1. Write create and get.
#   2. Write update with only the fields that were sent.
#
# WHAT DOES NOT GO HERE
#   - Knowledge of borrowers or users.
#
# REFERENCES
#   Workbook S6 L3 (partial update)
# ================================================================================================
