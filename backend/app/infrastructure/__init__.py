"""Adapters to the outside world: how data is stored (memory, SQL) and, later, files and PDFs.

Each entity declares WHAT it needs (the Protocol in repositories/<entity>_repository.py); the
classes here implement it. No domain layer imports from this package: only api/dependencies.py
chooses an implementation (dependency inversion, diagrams CL-2 and FL-5).
"""
