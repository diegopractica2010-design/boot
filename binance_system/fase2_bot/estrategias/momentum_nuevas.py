"""Estrategia de momentum para nuevas listings."""


class MomentumNuevas:
    """Define senales basicas para activos recien listados."""

    def evaluar(self, mercado: dict) -> str:
        return "esperar"

