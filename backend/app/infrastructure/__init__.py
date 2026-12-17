"""Adapters to the outside world: how data is stored (memory, SQL) and, later, files and PDFs.

app/repositories declares WHAT each service needs (a Protocol per entity); the classes here
implement it. Models, schemas, services and routers never import this package: only
api/dependencies.py chooses an implementation (dependency inversion, diagrams CL-2 and FL-5).
"""
