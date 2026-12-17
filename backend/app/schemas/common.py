"""Helpers shared by the schemas of every entity. No knowledge of any concrete entity."""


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
