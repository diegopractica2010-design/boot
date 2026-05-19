"""Vista resumen general."""


class Dashboard:
    """Prepara metricas compactas para una vista general."""

    def resumen(self, datos: dict) -> dict:
        return {"total_secciones": len(datos)}

