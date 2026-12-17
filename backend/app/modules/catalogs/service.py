"""Catalog rules (RN-20). One service serves the four catalogs: the type is a parameter (DRY).

Flow: router -> CatalogService -> CatalogRepository (Protocol). Read-only in F1.
"""

from collections.abc import Sequence

from app.core.exceptions import NotFoundError
from app.modules.catalogs.enums import CatalogType
from app.modules.catalogs.models import Catalog
from app.modules.catalogs.repository import CatalogRepository

# User-facing names for error messages. They are Spanish because the client shows them:
# "No existe anaquel con identificador 99". The enum values ("shelves") are for the API,
# not for people, so we do not put them in the message.
_RESOURCE_NAME: dict[CatalogType, str] = {
    CatalogType.ITEM_TYPES: "tipo de artículo",
    CatalogType.SHELVES: "anaquel",
    CatalogType.LOCATIONS: "ubicación de uso",
    CatalogType.PROGRAMS: "programa educativo",
}


class CatalogService:
    """Catalog rules: read-only in F1."""

    def __init__(self, repository: CatalogRepository) -> None:
        # Dependency injection: the service RECEIVES the repository, it never builds one.
        # The type is the Protocol (the contract), so this class works the same with the
        # memory repository (F1, tests) and the SQL one (F4) without changing a line.
        self._repository = repository

    def list(self, catalog_type: CatalogType, only_active: bool = True) -> Sequence[Catalog]:
        """Entries of one catalog. By default only the active ones (forms only offer those)."""
        # Pure delegation: there is no business rule to apply yet. It still goes through the
        # service (instead of the router calling the repository) so the router always talks
        # to ONE layer; when F2 adds rules, the router does not change.
        # An empty catalog is a valid answer (an empty list), never an error.
        return self._repository.list(catalog_type, only_active)

    def get(self, catalog_type: CatalogType, catalog_id: int) -> Catalog:
        """One entry. Raises NotFoundError if it does not exist in that catalog."""
        # 1. Ask the repository. Its answer is `Catalog | None`: it reports, it does not decide.
        entity = self._repository.get(catalog_type, catalog_id)

        # 2. The service decides what "not found" means: a domain error. It does NOT know
        #    about HTTP; the handler in main.py turns NotFoundError into a 404 response.
        if entity is None:
            raise NotFoundError(_RESOURCE_NAME[catalog_type], catalog_id)

        # 3. Type narrowing: after the `if ... raise`, mypy knows `entity` is `Catalog`, which
        #    matches the return type. Remove the `if` and mypy fails: the type checker
        #    enforces "never return None from get".
        return entity

    # F2 · create(catalog_type, data) -> ConflictError if the unique value already exists.
    # F2 · update / deactivate -> BusinessRuleError if records still use the entry (RN-20).
    # Not written now (YAGNI): no endpoint needs them in F1.
