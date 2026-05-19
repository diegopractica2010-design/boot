"""Compra y vende."""


class GestorOrdenes:
    """Coordina ordenes contra el exchange."""

    def crear_orden(self, simbolo: str, lado: str, cantidad: float) -> dict:
        return {"simbolo": simbolo, "lado": lado, "cantidad": cantidad, "estado": "pendiente"}

