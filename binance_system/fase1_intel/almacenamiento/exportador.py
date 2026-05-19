"""Genera archivos CSV y Excel."""

from pathlib import Path


class Exportador:
    """Exporta resultados a formatos tabulares."""

    def exportar_csv(self, filas: list[dict], destino: Path) -> Path:
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text("", encoding="utf-8")
        return destino

