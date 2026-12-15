"""Adapters to the outside world: how data is stored (memory, SQL) and, later, files and PDFs.

Modules declare WHAT they need (the Protocol in modules/<module>/repository.py); the classes
here implement it. Nothing in app/modules imports from this package: only api/dependencies.py
chooses an implementation (dependency inversion, diagrams CL-2 and FL-5).
"""
