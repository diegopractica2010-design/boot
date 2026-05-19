"""Reportes detallados."""


class Reportero:
    """Construye reportes legibles para decisiones."""

    def generar(self, datos: dict) -> str:
        return f"Reporte generado con {len(datos)} secciones."

