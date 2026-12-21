"""Borrower input and output contracts (diagram CL-6). Page: BorrowerPage.

The response nests the person, but the Borrower model only stores person_id. So the service
returns the pair (Borrower, Person) and the router builds the response with
BorrowerResponse.from_domain(borrower, person).
"""

from typing import Self

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

from app.core.pagination import Page, PageSlice
from app.enums.borrowers import BorrowerType
from app.models.borrower import Borrower
from app.models.person import Person
from app.schemas.common import InputSchema, reject_null
from app.schemas.person_schemas import PersonCreate, PersonResponse, PersonUpdate

INSTITUTIONAL_ID_MAX = 20  # decided 2026-12-15 (VARCHAR(20) in F3)
# Letters, digits and hyphens only: "0012345", "A-2024-117". Text, never a number (PT §7.1).
INSTITUTIONAL_ID_PATTERN = r"^[A-Za-z0-9-]+$"


class BorrowerBase(InputSchema):
    type: BorrowerType
    institutional_id: str = Field(
        min_length=1,
        max_length=INSTITUTIONAL_ID_MAX,
        pattern=INSTITUTIONAL_ID_PATTERN,
        examples=["0012345"],
    )
    program_id: int | None = Field(default=None, gt=0)


class BorrowerCreate(BorrowerBase):
    person: PersonCreate

    @model_validator(mode="after")
    def _staff_has_no_program(self) -> Self:
        # Shape rule, checkable with the request alone (PT §7.1): staff do not belong to an
        # academic program. Whether the program EXISTS needs data, so the service checks it.
        if self.type is BorrowerType.STAFF and self.program_id is not None:
            raise ValueError("El personal administrativo no tiene programa educativo")
        return self


class BorrowerUpdate(InputSchema):
    """Partial update; active=False deactivates (never deleted, RN-20).

    The staff/program rule cannot be checked here (type may not be sent): the service checks
    it against the stored borrower.
    """

    type: BorrowerType | None = None
    institutional_id: str | None = Field(
        default=None,
        min_length=1,
        max_length=INSTITUTIONAL_ID_MAX,
        pattern=INSTITUTIONAL_ID_PATTERN,
    )
    program_id: int | None = Field(default=None, gt=0)
    active: bool | None = None
    person: PersonUpdate | None = None

    # Omitted keeps the value; null erases it. Only program_id may be erased (no program).
    @field_validator("type", "institutional_id", "active", "person")
    @classmethod
    def _required_not_null(cls, value: object) -> object:
        return reject_null(value)


class BorrowerInDB(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    person_id: int
    type: BorrowerType
    institutional_id: str
    program_id: int | None
    active: bool


class BorrowerResponse(BorrowerInDB):
    person: PersonResponse

    @classmethod
    def from_domain(cls, borrower: Borrower, person: Person) -> Self:
        return cls(
            id=borrower.id,
            person_id=borrower.person_id,
            type=borrower.type,
            institutional_id=borrower.institutional_id,
            program_id=borrower.program_id,
            active=borrower.active,
            person=PersonResponse.model_validate(person),
        )


class BorrowerPage(Page[BorrowerResponse]):
    """GET /borrowers: one page of borrowers, each with its person."""

    @classmethod
    def from_domain(cls, page: PageSlice[tuple[Borrower, Person]]) -> Self:
        return cls(
            items=[BorrowerResponse.from_domain(b, p) for b, p in page.items],
            total=page.total,
            skip=page.skip,
            limit=page.limit,
        )
