"""Diario del sistema."""

import logging
from logging import Logger

from binance_system.core.config import CONFIG


def obtener_logger(nombre: str) -> Logger:
    """Crea o recupera un logger con formato estandar."""

    logger = logging.getLogger(nombre)
    if logger.handlers:
        return logger

    logger.setLevel(CONFIG.log_level)
    handler = logging.StreamHandler()
    handler.setFormatter(
        logging.Formatter(
            "%(asctime)s | %(levelname)s | %(name)s | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )
    )
    logger.addHandler(handler)
    return logger

