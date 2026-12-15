# ================================================================================================
# FILE: app/modules/catalogs/models.py
# LAYER: Model   ·   PHASE: 1  (changes in: F4 (SQLAlchemy base class))
# ------------------------------------------------------------------------------------------------
# PURPOSE
#   Entities of the four catalogs that the HOR keeps as tables.
#
# WHAT GOES HERE
#   - ItemType: id, name (unique), active.
#   - Shelf: id, code (unique), description, active.
#   - UsageLocation: id, building, area_type, description, active.
#   - AcademicProgram: id, code (unique), name, active.
#   - Field names match the ER columns (PT §7, see the glossary in docs/Instruction.md) so that
#     Phase 4 only changes the base class.
#
# HOW TO BUILD IT (in this order)
#   1. Define each entity as a simple dataclass with the fields above.
#   2. All of them include 'active': catalogs are deactivated, never deleted (RN-20).
#   3. Define an alias that groups the four catalogs if the generic service needs it.
#
# WHAT DOES NOT GO HERE
#   - Importing FastAPI or Pydantic.
#   - Rules that depend on other modules.
#
# REFERENCES
#   PT §5 and §7 (catalogs) · RN-20
# ================================================================================================
