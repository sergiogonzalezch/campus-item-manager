"""Errores de dominio: lo que un service lanza cuando una regla del negocio impide la operación.

No conocen HTTP: `estado_http` es solo una sugerencia que lee el handler de `main.py`
(en la Fase 2 el handler se mueve a `core/error_handlers.py` y se agrega `codigo_error`).

Jerarquía (diagrama CL-3):

    ErrorDeDominio
    ├── NoEncontradoError     404  el recurso no existe
    ├── ConflictoError        409  el estado actual impide la operación
    └── ReglaDeNegocioError   422  una regla del HOR se incumple
"""

from typing import Any, ClassVar


class ErrorDeDominio(Exception):
    """Base de todos los errores del negocio. Un solo handler atrapa a todas sus hijas."""

    estado_http: ClassVar[int] = 400

    def __init__(self, mensaje: str, *, detalles: dict[str, Any] | None = None) -> None:
        super().__init__(mensaje)
        self.mensaje = mensaje
        # Datos útiles para el cliente: ids faltantes, artículos afectados, etc.
        self.detalles: dict[str, Any] = detalles or {}


class NoEncontradoError(ErrorDeDominio):
    """El recurso pedido no existe.

    `identificador` puede ser un id o una lista de ids (por ejemplo, los artículos que faltan
    en una entrega, FL-2).
    """

    estado_http: ClassVar[int] = 404

    def __init__(self, recurso: str, identificador: int | str | list[int]) -> None:
        self.recurso = recurso
        self.identificador = identificador
        super().__init__(
            f"No existe {recurso} con identificador {identificador}",
            detalles={"recurso": recurso, "identificador": identificador},
        )


class ConflictoError(ErrorDeDominio):
    """El estado actual impide la operación: artículo no disponible, detalle ya devuelto…"""

    estado_http: ClassVar[int] = 409


class ReglaDeNegocioError(ErrorDeDominio):
    """Una regla del HOR se incumple y no encaja como inexistencia ni como conflicto."""

    estado_http: ClassVar[int] = 422
