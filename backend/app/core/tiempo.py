"""Un único lugar para obtener la hora actual. Todas las fechas se guardan en UTC (PT §7.1).

En la Fase 8 se agregan aquí las conversiones del día institucional a UTC.
"""

from datetime import UTC, datetime


def ahora_utc() -> datetime:
    """Fecha y hora actual con zona UTC explícita. Úsala en vez de `datetime.now()`."""
    return datetime.now(UTC)
