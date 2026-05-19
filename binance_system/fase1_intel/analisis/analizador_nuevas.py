"""Analisis de nuevas listings y patrones de pump/dump."""


class AnalizadorNuevas:
    """Evalua comportamiento temprano de nuevos listados."""

    def analizar(self, eventos: list[dict]) -> dict:
        return {"eventos": len(eventos)}

