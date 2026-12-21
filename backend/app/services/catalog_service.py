"""Catalog rules (RN-20). One service serves the four catalogs: the type is a parameter (DRY).

Flow: router -> CatalogService -> CatalogRepository (Protocol).

RN-20, as applied here: an entry is never deleted, it is deactivated with an update. A
deactivated entry stays valid for the records that ALREADY point to it (an item keeps its
shelf), but no NEW reference may point to it: get_active() is what the other services call
when a record is created or its reference changes.
"""

from dataclasses import replace

from app.core.exceptions import ConflictError, DuplicateError, NotFoundError
from app.core.pagination import PageSlice
from app.enums.catalogs import CatalogType
from app.filters.catalog_filters import CatalogQuery
from app.models.catalog import ENTITY_CLASS, Catalog
from app.repositories.catalog_repository import CatalogRepository
from app.schemas.catalog_schemas import CatalogCreate, CatalogUpdate

# User-facing names for error messages. They are Spanish because the client shows them:
# "No existe anaquel con identificador 99". The enum values ("shelves") are for the API,
# not for people, so we do not put them in the message.
_RESOURCE_NAME: dict[CatalogType, str] = {
    CatalogType.ITEM_TYPES: "tipo de artículo",
    CatalogType.SHELVES: "anaquel",
    CatalogType.LOCATIONS: "ubicación de uso",
    CatalogType.PROGRAMS: "programa educativo",
}


# The fields that make an entry unique (the same ones as each model's unique_key()).
_KEY_FIELDS: dict[CatalogType, tuple[str, ...]] = {
    CatalogType.ITEM_TYPES: ("name",),
    CatalogType.SHELVES: ("code",),
    CatalogType.LOCATIONS: ("building", "area_type", "description"),
    CatalogType.PROGRAMS: ("code",),
}


class CatalogService:
    """Catalog rules: list, read, create and update (deactivate) the four catalogs."""

    def __init__(self, repository: CatalogRepository) -> None:
        # Dependency injection: the service RECEIVES the repository, it never builds one.
        # The type is the Protocol (the contract), so this class works the same with the
        # memory repository (F1, tests) and the SQL one (F4) without changing a line.
        self._repository = repository

    def list(self, catalog_type: CatalogType, query: CatalogQuery) -> PageSlice[Catalog]:
        """One page of a catalog. By default only the active entries (forms only offer those)."""
        # Pure delegation: filtering, counting and cutting the page are the repository's job
        # (SQ-3). It still goes through the service so the route always talks to ONE layer.
        # An empty catalog is a valid answer (an empty page), never an error.
        return self._repository.list(catalog_type, query)

    def get(self, catalog_type: CatalogType, catalog_id: int) -> Catalog:
        """One entry. Raises NotFoundError if it does not exist in that catalog."""
        # 1. Ask the repository. Its answer is `Catalog | None`: it reports, it does not decide.
        entity = self._repository.get(catalog_type, catalog_id)

        # 2. The service decides what "not found" means: a domain error. It does NOT know
        #    about HTTP; core/error_handlers.py turns NotFoundError into a 404 response.
        if entity is None:
            raise NotFoundError(_RESOURCE_NAME[catalog_type], catalog_id)

        # 3. Type narrowing: after the `if ... raise`, mypy knows `entity` is `Catalog`, which
        #    matches the return type. Remove the `if` and mypy fails: the type checker
        #    enforces "never return None from get".
        return entity

    def get_active(self, catalog_type: CatalogType, catalog_id: int) -> Catalog:
        """An entry that a NEW reference may point to: it exists (404) and is active (409)."""
        entity = self.get(catalog_type, catalog_id)
        if not entity.active:
            raise ConflictError(
                f"El {_RESOURCE_NAME[catalog_type]} {catalog_id} está inactivo",
                details={"catalog_type": catalog_type, "id": catalog_id},
            )
        return entity

    # ------------------------------------------------------------------------------ writes
    def create(self, catalog_type: CatalogType, data: CatalogCreate) -> Catalog:
        # The schema fields match the dataclass, so the dump builds the entity directly.
        # New entries start active; id 0 until the repository assigns one.
        entity = ENTITY_CLASS[catalog_type](**data.model_dump())
        self._ensure_unique(catalog_type, entity, own_id=None)
        return self._repository.add(catalog_type, entity)

    def update(self, catalog_type: CatalogType, catalog_id: int, data: CatalogUpdate) -> Catalog:
        """Partial update. {"active": false} deactivates and {"active": true} reactivates."""
        current = self.get(catalog_type, catalog_id)
        target = replace(current, **data.model_dump(exclude_unset=True))
        # Only check uniqueness when the key really changes (renaming to itself is fine).
        if target.unique_key() != current.unique_key():
            self._ensure_unique(catalog_type, target, own_id=catalog_id)
        updated = self._repository.update(catalog_type, target)
        if updated is None:
            raise NotFoundError(_RESOURCE_NAME[catalog_type], catalog_id)
        return updated

    def _ensure_unique(
        self, catalog_type: CatalogType, entity: Catalog, *, own_id: int | None
    ) -> None:
        """RN-26: no two entries of one catalog share their key (case-insensitive)."""
        other = self._repository.find_by_unique_key(catalog_type, entity.unique_key())
        if other is not None and other.id != own_id:
            fields = _KEY_FIELDS[catalog_type]
            values = [getattr(entity, name) for name in fields]
            shown = " · ".join(str(v) for v in values if v)
            raise DuplicateError(
                f"Ya existe un {_RESOURCE_NAME[catalog_type]} {shown}",
                field=", ".join(fields),
                value=values[0] if len(values) == 1 else values,
            )
