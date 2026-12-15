# ================================================================================================
# FILE: app/api/dependencies.py
# LAYER: API · Dependency wiring   ·   PHASE: 1
#   (changes in: F4 (session and unit of work), F5 (operator from the session))
# ------------------------------------------------------------------------------------------------
# PURPOSE
#   Decide which concrete instance each route receives. It is the only place where
#   implementations are chosen.
#
# WHAT GOES HERE
#   - Repository providers: return the single in-memory instance in F1 (F4: they receive a
#     database session).
#   - Service providers: build each service with the repositories it needs.
#   - get_current_operator(): in F1 returns the demo operator from settings; in F5 it reads the
#     session (RN-18).
#   - All of them are small functions meant to be used with Depends() and replaced in tests.
#
# HOW TO BUILD IT (in this order)
#   1. Create one instance per in-memory repository at import time (data must be shared between
#      requests).
#   2. Write one provider per repository and per service.
#   3. Write get_current_operator with the operator from settings.
#
# WHAT DOES NOT GO HERE
#   - Business rules.
#   - HTTP logic other than handing out dependencies.
#
# REFERENCES
#   Workbook S5 L5 and S6 L3 (Step 4: dependencies.py) · PT §4.2
# ================================================================================================
