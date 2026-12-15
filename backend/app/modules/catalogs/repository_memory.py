# ================================================================================================
# FILE: app/modules/catalogs/repository_memory.py
# LAYER: Repository · Memory   ·   PHASE: 1
# ------------------------------------------------------------------------------------------------
# PURPOSE
#   In-memory implementation of the contract, using dictionaries. Kept afterwards for unit
#   tests.
#
# WHAT GOES HERE
#   - One dictionary per catalog and one ID counter per catalog.
#   - The Protocol methods, with the same names and signatures.
#   - A seeding method that loads the data from seed_data.py.
#
# HOW TO BUILD IT (in this order)
#   1. Implement every Protocol method.
#   2. Return None when something does not exist: the error decision belongs to the service.
#   3. Seed the data on construction.
#
# WHAT DOES NOT GO HERE
#   - Raising domain errors (the service does that).
#   - Business rules.
#
# REFERENCES
#   Workbook S6 L3 (service with a dictionary) · PT §4.2
# ================================================================================================
