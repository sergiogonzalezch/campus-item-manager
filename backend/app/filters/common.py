"""Pieces shared by the filters of every listing. No knowledge of any concrete entity."""

from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field

# Searches shorter than this match almost everything and are useless in a selector.
TEXT_MIN = 2
TEXT_MAX = 90


class FilterSchema(BaseModel):
    """Base of every filter model (D-17).

    - extra="forbid": an unknown or misspelled query parameter (?onl_available=true) answers
      422 instead of being silently ignored. The pagination parameters are known because each
      listing's query model inherits from PaginationParams too.
    - str_strip_whitespace: ?text=%20laptop%20 searches "laptop".
    """

    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)


# The free-text search parameter, with the same limits in every listing. Each filter adds its
# own description: `text: SearchText = Field(None, description="...")`.
SearchText = Annotated[str | None, Field(min_length=TEXT_MIN, max_length=TEXT_MAX)]
