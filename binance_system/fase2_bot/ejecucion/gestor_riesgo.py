"""Stop loss y take profit."""


class GestorRiesgo:
    """Calcula limites de riesgo por operacion."""

    def calcular_stop_loss(self, precio_entrada: float, porcentaje: float) -> float:
        return precio_entrada * (1 - porcentaje)

