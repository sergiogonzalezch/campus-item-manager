"""Application configuration in a single place.

This is a real configuration file (not a template): all code reads from `settings`.
Each phase adds only the settings it needs (YAGNI). Values come from environment variables
with the CIM_ prefix or from a .env file.
"""

from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings. Phase 1: only what the core needs."""

    model_config = SettingsConfigDict(
        env_prefix="CIM_",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # App identity: read by /docs and the health check.
    app_name: str = "Campus Item Manager"
    version: str = "0.1.0"
    environment: Literal["development", "testing", "production"] = "development"

    # Prefix of the versioned API (PT §14).
    api_prefix: str = "/api/v1"

    # Origins CORS lets through: explicit and without a trailing slash.
    cors_origins: list[str] = [
        "http://localhost:4200",
        "http://127.0.0.1:4200",
        "http://localhost:5500",
    ]

    # Institution time zone. Dates are stored in UTC (PT §7.1).
    timezone: str = "America/Mexico_City"

    # Phase 1 demo operator. Phase 5 replaces it with the session (RN-18).
    demo_operator_id: int = 1

    # Added later, in their phase (do not write them earlier):
    #   F4  database_url, pool_size
    #   F5  session_duration_minutes, cookie_secure, secret_key
    #   F6  files_dir, image_max_bytes
    #   F12 ai_provider, ai_model, assistant_row_limit


# The only instance: all code imports this same object.
settings = Settings()
