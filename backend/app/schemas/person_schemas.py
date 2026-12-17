"""Person data contracts, reused nested inside borrowers (F1) and users (F5). See CL-5.

Length limits (decided 2026-12-15, also the VARCHAR sizes of F3): change them only here.
"""

from pydantic import BaseModel, ConfigDict, Field, computed_field, field_validator

from app.schemas.common import reject_null

# A pragmatic email shape check (something@domain.tld). Full validation would need the
# email-validator package; this is enough to reject obvious mistakes with a 422.
EMAIL_PATTERN = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"

NAME_MAX = 60  # fits long compound names ("María de los Ángeles Guadalupe" = 30)
EMAIL_MAX = 254  # the standard maximum (RFC 5321): never reject a valid address


class _InputSchema(BaseModel):
    """Input rules shared by Create and Update: unknown fields -> 422, trimmed strings."""

    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)


class PersonBase(_InputSchema):
    given_names: str = Field(min_length=1, max_length=NAME_MAX, examples=["Ana María"])
    first_surname: str = Field(min_length=1, max_length=NAME_MAX, examples=["López"])
    second_surname: str | None = Field(default=None, max_length=NAME_MAX)
    institutional_email: str | None = Field(
        default=None, max_length=EMAIL_MAX, pattern=EMAIL_PATTERN, examples=["ana@campus.mx"]
    )


class PersonCreate(PersonBase):
    pass


class PersonUpdate(_InputSchema):
    """Partial update: the service applies only the fields that were sent (exclude_unset)."""

    given_names: str | None = Field(default=None, min_length=1, max_length=NAME_MAX)
    first_surname: str | None = Field(default=None, min_length=1, max_length=NAME_MAX)
    second_surname: str | None = Field(default=None, max_length=NAME_MAX)
    institutional_email: str | None = Field(
        default=None, max_length=EMAIL_MAX, pattern=EMAIL_PATTERN
    )

    # Omitted keeps the value; null erases it. Only the optional fields may be erased.
    @field_validator("given_names", "first_surname")
    @classmethod
    def _required_not_null(cls, value: str | None) -> str:
        return reject_null(value)


class PersonInDB(PersonBase):
    # Output schemas are built from the dataclass and must not reject stored data.
    model_config = ConfigDict(from_attributes=True, extra="ignore")

    id: int


class PersonResponse(PersonInDB):
    @computed_field  # type: ignore[prop-decorator]
    @property
    def full_name(self) -> str:
        parts = [self.given_names, self.first_surname, self.second_surname]
        return " ".join(part for part in parts if part)
