"""Configuracion central del sistema."""

from dataclasses import dataclass
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
REPORTS_DIR = BASE_DIR / "reportes_generados"


@dataclass(frozen=True)
class BinanceConfig:
    """Parametros basicos para conectores de Binance."""

    spot_base_url: str = "https://api.binance.com"
    futures_base_url: str = "https://fapi.binance.com"
    timeout_seconds: int = 20
    max_retries: int = 3


@dataclass(frozen=True)
class SystemConfig:
    """Configuracion general compartida."""

    data_dir: Path = DATA_DIR
    reports_dir: Path = REPORTS_DIR
    log_level: str = "INFO"
    binance: BinanceConfig = BinanceConfig()


CONFIG = SystemConfig()

