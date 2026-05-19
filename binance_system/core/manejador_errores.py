"""Plan B ante fallos controlados."""

from collections.abc import Callable
from typing import TypeVar

from binance_system.core.logger import obtener_logger


T = TypeVar("T")
logger = obtener_logger(__name__)


def ejecutar_seguro(operacion: Callable[[], T], valor_por_defecto: T) -> T:
    """Ejecuta una operacion y devuelve un valor de respaldo si falla."""

    try:
        return operacion()
    except Exception as exc:  # noqa: BLE001 - frontera defensiva del sistema
        logger.exception("Fallo controlado: %s", exc)
        return valor_por_defecto

