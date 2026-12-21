"""Error responses for the OpenAPI documentation: what each route can answer besides success.

The models describe the bodies that core/error_handlers.py builds; they are documentation
only (no route returns them directly). Routes declare their errors with
`responses=errors(404, 409)`, so Swagger and the generated frontend types know them.
"""

from typing import Any

from pydantic import BaseModel, Field


class ErrorBody(BaseModel):
    """Domain and HTTP errors (PT §14)."""

    detail: str = Field(examples=["No existe artículo con identificador 99"])
    error_code: str = Field(
        description="Código estable para el frontend: NOT_FOUND, CONFLICT, DUPLICATE, "
        "BUSINESS_RULE, INTERNAL_ERROR…",
        examples=["NOT_FOUND"],
    )
    status_code: int = Field(examples=[404])
    correlation_id: str | None = Field(
        description="El mismo valor que la cabecera X-Request-ID.",
        examples=["3b13236e-287f-4272-a9dd-e552882f764f"],
    )
    details: dict[str, Any] | None = Field(
        default=None, examples=[{"resource": "artículo", "identifier": 99}]
    )


class ValidationErrorBody(BaseModel):
    """Invalid request (422): FastAPI's standard format plus the correlation ID."""

    detail: list[dict[str, Any]] = Field(
        examples=[[{"type": "missing", "loc": ["body", "name"], "msg": "Field required"}]]
    )
    correlation_id: str | None


_DESCRIPTIONS: dict[int, str] = {
    404: "No existe el recurso o una de sus referencias (NOT_FOUND).",
    409: "El estado actual lo impide (CONFLICT) o un valor único ya existe (DUPLICATE).",
}

_VALIDATION = "Datos inválidos: formato de FastAPI con la lista de campos."
_VALIDATION_OR_RULE = (
    "Datos inválidos (formato de FastAPI) o una regla de negocio lo impide (BUSINESS_RULE)."
)


def errors(*status_codes: int, business_rule: bool = False) -> dict[int | str, dict[str, Any]]:
    """The `responses` of a route. 422 is always documented; business_rule=True adds the
    BUSINESS_RULE body to it, for routes whose service can raise BusinessRuleError."""
    responses: dict[int | str, dict[str, Any]] = {
        code: {"model": ErrorBody, "description": _DESCRIPTIONS[code]} for code in status_codes
    }
    responses[422] = (
        {"model": ValidationErrorBody | ErrorBody, "description": _VALIDATION_OR_RULE}
        if business_rule
        else {"model": ValidationErrorBody, "description": _VALIDATION}
    )
    return responses
