"""Pieces shared by the schemas of every entity. No knowledge of any concrete entity.

The only file in schemas/ that does not belong to an entity (Instruction.md §5). Entity
schema files import from here; this file imports nothing from them.
"""

from pydantic import BaseModel, ConfigDict


class InputSchema(BaseModel):
    """Base of every input schema (Create, Update, return lines…).

    - extra="forbid": unknown fields -> 422, so a client cannot send id, status or dates
      that the server decides.
    - str_strip_whitespace: "  INV-001 " is stored as "INV-001".

    Output schemas (InDB, Response) do NOT inherit from it: they are built from stored data
    and must not reject it.
    """

    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)


def reject_null[T](value: T | None) -> T:
    """Reject an explicit null in a partial update (PATCH).

    Update schemas declare every field as `X | None = None` so it can be omitted. But an
    omitted field and a field sent as null are different: omitted keeps the stored value
    (exclude_unset), null asks to erase it. Fields the domain requires cannot be erased, so
    their null is a 422 here, before the service stores it. Pydantic does not run field
    validators on defaults, so an omitted field never reaches this function.
    """
    if value is None:
        # Spanish: the client sees it inside the 422.
        raise ValueError("No puede ser nulo: omite el campo si no quieres cambiarlo")
    return value
