"""Domain errors: what a service raises when a business rule prevents the operation.

They know nothing about HTTP: `http_status` is only a hint read by the single handler in
`core/error_handlers.py`. `error_code` is the stable, machine-readable name of the error: the
frontend branches on it, never on the Spanish message (PT §14).

Messages are user-facing, so they are written in Spanish.

Hierarchy (diagram CL-3):

    DomainError                      error_code
    ├── NotFoundError       404      NOT_FOUND        the resource does not exist
    ├── ConflictError       409      CONFLICT         the current state prevents the operation
    │   └── DuplicateError  409      DUPLICATE        a unique value is already taken (RN-26)
    └── BusinessRuleError   422      BUSINESS_RULE    a business rule does not allow the request

A subclass only sets `http_status` and `error_code`; the handler never needs to change.
"""

from typing import Any, ClassVar


class DomainError(Exception):
    """Base of every business error. A single handler catches all of its subclasses."""

    http_status: ClassVar[int] = 400
    error_code: ClassVar[str] = "DOMAIN_ERROR"

    def __init__(self, message: str, *, details: dict[str, Any] | None = None) -> None:
        super().__init__(message)
        self.message = message
        # Useful data for the client: missing ids, affected items, etc.
        self.details: dict[str, Any] = details or {}


class NotFoundError(DomainError):
    """The requested resource does not exist.

    `resource` is a user-facing label in Spanish ("artículo", "prestatario").
    `identifier` can be an id or a list of ids (for example, the items missing from a
    checkout, FL-2).
    """

    http_status: ClassVar[int] = 404
    error_code: ClassVar[str] = "NOT_FOUND"

    def __init__(self, resource: str, identifier: int | str | list[int]) -> None:
        self.resource = resource
        self.identifier = identifier
        super().__init__(
            f"No existe {resource} con identificador {identifier}",
            details={"resource": resource, "identifier": identifier},
        )


class ConflictError(DomainError):
    """The current state prevents the operation: item not available, already returned…"""

    http_status: ClassVar[int] = 409
    error_code: ClassVar[str] = "CONFLICT"


class DuplicateError(ConflictError):
    """A value that must be unique is already used by another record (RN-26).

    Asset tag, barcode, institutional ID, institutional email, catalog code or name. It is a
    ConflictError (409): the request would be valid if that other record did not exist.
    `details` names the field and the value, so the frontend can show the error next to it.
    """

    error_code: ClassVar[str] = "DUPLICATE"

    def __init__(self, message: str, *, field: str, value: object) -> None:
        super().__init__(message, details={"field": field, "value": value})


class BusinessRuleError(DomainError):
    """The request is well formed, but a business rule does not allow it.

    Use it when the data is valid in shape (the schema accepted it) and every referenced
    resource exists, yet the domain forbids the operation as asked: a due date in the past,
    a loan item that belongs to another loan, staff with an academic program.

    Choosing between the three:
      - NotFoundError (404): something referenced does not exist.
      - ConflictError (409): it would be allowed, but the CURRENT STATE prevents it now
        (item already on loan, already returned, inactive borrower, duplicate value).
        Retrying later may work.
      - BusinessRuleError (422): the request itself breaks a rule; retrying it unchanged
        will always fail.
    """

    http_status: ClassVar[int] = 422
    error_code: ClassVar[str] = "BUSINESS_RULE"
