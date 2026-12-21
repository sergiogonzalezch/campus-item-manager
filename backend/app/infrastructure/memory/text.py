"""Text matching of the memory repositories: case- and accent-insensitive, like MySQL's default
collation (utf8mb4_0900_ai_ci), so "lopez" finds "López" before and after F4.
"""

import unicodedata


def normalize(text: str) -> str:
    decomposed = unicodedata.normalize("NFKD", text.casefold())
    return "".join(char for char in decomposed if not unicodedata.combining(char))


def contains(haystack: str | None, needle: str) -> bool:
    return haystack is not None and normalize(needle) in normalize(haystack)
