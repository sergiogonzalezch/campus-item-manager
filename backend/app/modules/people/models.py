"""A person's identity, shared by borrowers (F1) and users (F5) (PT §6, §7)."""

from dataclasses import dataclass


@dataclass(kw_only=True)
class Person:
    """Identity of a human, shared by borrowers and users."""

    id: int = 0
    given_names: str
    first_surname: str
    second_surname: str | None = None
    institutional_email: str | None = None

    @property
    def full_name(self) -> str:
        parts = [self.given_names, self.first_surname, self.second_surname]
        return " ".join(part for part in parts if part)
