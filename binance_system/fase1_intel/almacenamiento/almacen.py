"""Base de datos local."""

from pathlib import Path

from binance_system.core.config import CONFIG


class Almacen:
    """Administra el almacenamiento local de datos."""

    def __init__(self, ruta: Path = CONFIG.data_dir) -> None:
        self.ruta = ruta
        self.ruta.mkdir(parents=True, exist_ok=True)

