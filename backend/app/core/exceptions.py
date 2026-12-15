"""Domain errors: what a service raises when a business rule prevents the operation.

They know nothing about HTTP: `http_status` is only a hint read by the handler in `main.py`
(in Phase 2 the handler moves to `core/error_handlers.py` and `error_code` is added).

Messages are user-facing, so they are written in Spanish.

Hierarchy (diagram CL-3):

    DomainError
    ├── NotFoundError       404  the resource does not exist
    ├── ConflictError       409  the current state prevents the operation
    └── BusinessRuleError   422  a HOR rule is broken
"""

from typing import Any, ClassVar


class DomainError(Exception):
    """Base of every business error. A single handler catches all of its subclasses."""

    http_status: ClassVar[int] = 400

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


class BusinessRuleError(DomainError):
    """A HOR rule is broken and it is neither a missing resource nor a conflict."""

    http_status: ClassVar[int] = 422
