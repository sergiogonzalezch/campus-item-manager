# ================================================================================================
# FILE: app/modules/catalogs/repository.py
# LAYER: Repository · Contract   ·   PHASE: 1
# ------------------------------------------------------------------------------------------------
# PURPOSE
#   Define WHAT the service needs from the data, without saying how it is stored (dependency
#   inversion).
#
# WHAT GOES HERE
#   - A Protocol with: list(type, only_active), get(type, id), add(type, entity),
#     update(type, entity).
#   - Use the types from models.py in the signatures.
#
# HOW TO BUILD IT (in this order)
#   1. Write the Protocol with the four operations.
#   2. No logic: only signatures and a one-line docstring per operation.
#
# WHAT DOES NOT GO HERE
#   - Implementations.
#   - Business rules.
#
# REFERENCES
#   Workbook S8 L7 (repository pattern) · PT §4.2
# ================================================================================================
