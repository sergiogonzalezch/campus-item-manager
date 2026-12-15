# ================================================================================================
# FILE: app/modules/borrowers/schemas.py
# LAYER: Schema   ·   PHASE: 1
# ------------------------------------------------------------------------------------------------
# PURPOSE
#   Input and output contracts of borrowers.
#
# WHAT GOES HERE
#   - BorrowerBase: type, institutional_id, optional program_id.
#   - BorrowerCreate(Base): adds person (nested PersonCreate).
#   - BorrowerUpdate: everything optional; includes 'active' to deactivate and an optional
#     person.
#   - BorrowerInDB(Base): adds id, person_id and active.
#   - BorrowerResponse(InDB): adds the nested person (PersonResponse). See diagram CL-6.
#   - F2: BorrowerPage (items, total, skip, limit).
#
# HOW TO BUILD IT (in this order)
#   1. Define the schemas with constraints in Field.
#   2. Use extra='forbid' and whitespace stripping.
#   3. Check that program_id is only sent when it makes sense (PT §7.1).
#
# WHAT DOES NOT GO HERE
#   - Rules that query data (they belong in the service).
#
# REFERENCES
#   Workbook S5 L2 (nested models) and S6 L5
# ================================================================================================
