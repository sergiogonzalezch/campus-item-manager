"""How every list is paginated, defined once (DRY). No knowledge of any concrete entity.

Three pieces, one per layer that needs them:

- PaginationParams: the `skip` and `limit` query parameters. Each listing has ONE query model
  that inherits from its filters AND from this class (`ItemQuery(ItemFilters,
  PaginationParams)`, decision D-17): two separate models with extra="forbid" would reject each
  other's parameters.
- PageSlice[T]: what a repository returns: the page of rows plus the total that matched the
  filters, counted BEFORE cutting the page (diagram SQ-3). A plain dataclass, so repositories
  and services do not depend on Pydantic.
- Page[T]: the response body {items, total, skip, limit}. Each entity declares its own page
  (`class ItemPage(Page[ItemResponse])`) so OpenAPI shows a clear name.

paginate() cuts a list in memory; the F4 SQL repositories use OFFSET/LIMIT and COUNT instead,
and return the same PageSlice.
"""

from collections.abc import Iterable, Sequence
from dataclasses import dataclass

from pydantic import BaseModel, ConfigDict, Field

DEFAULT_LIMIT = 20
MAX_LIMIT = 100


class PaginationParams(BaseModel):
    """`skip` and `limit`, validated declaratively: limit=500 or skip=-1 answer 422."""

    model_config = ConfigDict(extra="forbid")

    skip: int = Field(0, ge=0, description="Cuántos registros saltar desde el inicio.")
    limit: int = Field(
        DEFAULT_LIMIT,
        ge=1,
        le=MAX_LIMIT,
        description=f"Cuántos registros devolver (máximo {MAX_LIMIT}).",
    )


@dataclass(frozen=True, kw_only=True)
class PageSlice[T]:
    """One page of rows and the total that matched, as a repository returns it."""

    items: Sequence[T]
    total: int
    skip: int
    limit: int

    def with_items[U](self, items: Sequence[U]) -> "PageSlice[U]":
        """The same page with its rows replaced (for example, rows enriched by a service)."""
        return PageSlice(items=items, total=self.total, skip=self.skip, limit=self.limit)


def paginate[T](rows: Iterable[T], pagination: PaginationParams) -> PageSlice[T]:
    """Count every row, then cut the page. Rows must already be filtered and ordered."""
    matched = list(rows)
    end = pagination.skip + pagination.limit
    return PageSlice(
        items=matched[pagination.skip : end],
        total=len(matched),
        skip=pagination.skip,
        limit=pagination.limit,
    )


class Page[T](BaseModel):
    """Response body of every listing (PT §14)."""

    items: list[T]
    total: int = Field(description="Registros que cumplen los filtros, en todas las páginas.")
    skip: int
    limit: int
