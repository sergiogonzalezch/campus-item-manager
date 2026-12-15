# ================================================================================================
# FILE: app/modules/people/service.py           YOUR STEP 1 of 2 (then borrowers/service.py)
# LAYER: Service   ·   PHASE: 1  (changes in: F2 (duplicate email -> ConflictError))
# ------------------------------------------------------------------------------------------------
# WHO CALLS IT
#   Not a router: BorrowerService (F1) and UserService (F5). People have no endpoints of their
#   own; they are created and edited through a borrower.
#
# NEW CONCEPT: partial update (PATCH)
#   PersonUpdate has every field optional. "Not sent" and "sent as null" are different:
#     {"second_surname": null}  -> the client wants to ERASE it.
#     {}                        -> the client did not touch it.
#   data.model_dump(exclude_unset=True) returns ONLY the keys the client sent, so None values
#   in it are real "erase" requests. Then dataclasses.replace(person, **changes) builds the new
#   version without mutating the old one.
#
# WHEN YOU FINISH
#   Delete the TODOs, the NotImplementedError lines and the noqa; reduce this header to a
#   one-line docstring; run `uv run ruff format . && uv run ruff check . && uv run mypy app`.
#
# REFERENCES
#   Workbook S6 L3 (partial update) · diagram CL-5
# ================================================================================================

from dataclasses import replace  # noqa: F401  (used in TODO 4)

from app.core.exceptions import NotFoundError  # noqa: F401  (used in TODO 3)
from app.modules.people.models import Person
from app.modules.people.repository import PersonRepository
from app.modules.people.schemas import PersonCreate, PersonUpdate


class PersonService:
    def __init__(self, repository: PersonRepository) -> None:
        # TODO 1 · Store the repository (same as CatalogService).
        raise NotImplementedError

    def create(self, data: PersonCreate) -> Person:
        # TODO 2 · Build a Person from the schema and add it through the repository.
        #   Hint: Person(**data.model_dump()) works because the field names match.
        #   Return what add() returns (it carries the new id).
        raise NotImplementedError

    def get(self, person_id: int) -> Person:
        # TODO 3 · Same pattern as CatalogService.get: None -> NotFoundError("persona", id).
        raise NotImplementedError

    def update(self, person_id: int, data: PersonUpdate) -> Person:
        # TODO 4 · Partial update, in three lines:
        #   a) current = self.get(person_id)                  (reuse: it already raises 404)
        #   b) changes = data.model_dump(exclude_unset=True)
        #   c) updated = replace(current, **changes), save it with the repository's update and
        #      return it. (update() returns Person | None; after get() it cannot be None, but
        #      mypy does not know that: handle the None as in get().)
        raise NotImplementedError
