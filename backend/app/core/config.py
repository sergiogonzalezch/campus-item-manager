"""Configuración de la aplicación en un solo lugar.

Es un archivo de configuración real (no una plantilla): todo el código lee de `settings`.
Cada fase agrega solo los ajustes que necesita (YAGNI). Los valores salen de variables de
entorno con el prefijo PRESTAMOS_ o de un archivo .env.
"""

from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Ajustes de la aplicación. Fase 1: solo lo que el tronco necesita."""

    model_config = SettingsConfigDict(
        env_prefix="PRESTAMOS_",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # Identidad de la app: la leen /docs y el health check.
    app_name: str = "Campus Item Manager"
    version: str = "0.1.0"
    entorno: Literal["desarrollo", "pruebas", "produccion"] = "desarrollo"

    # Prefijo de la API versionada (PT §14).
    api_prefix: str = "/api/v1"

    # Orígenes que CORS deja pasar: explícitos y sin diagonal final.
    cors_origins: list[str] = ["http://localhost:4200", "http://127.0.0.1:4200", "http://localhost:5500"]

    # Zona horaria de la institución. Las fechas se guardan en UTC (PT §7.1).
    zona_horaria: str = "America/Mexico_City"

    # Operador de demostración de la Fase 1. La Fase 5 lo sustituye por la sesión (RN-18).
    operador_demo_id: int = 1

    # Se agregan después, en su fase (no los escribas antes):
    #   F4  database_url, pool_size
    #   F5  sesion_duracion_minutos, cookie_secure, clave_secreta
    #   F6  carpeta_archivos, imagen_max_bytes
    #   F12 proveedor_ia, modelo_ia, limite_filas_asistente


# La única instancia: todo el código importa este mismo objeto.
settings = Settings()
