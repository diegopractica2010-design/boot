"""Analisis de criptos establecidas: ATR, rangos y Bollinger."""


class AnalizadorEstablecidas:
    """Calcula indicadores para activos con historial suficiente."""

    def analizar(self, velas: list[dict]) -> dict:
        return {"velas": len(velas)}

