# Funciones chicas para mostrar datos: dinero en pesos, texto de cada nivel de stock
# y el cálculo de RN-16 para el aviso del diálogo. No usa PySide6: se puede probar sola.
from decimal import Decimal

TEXTO_ESTADO = {
    "suficiente": "Suficiente",
    "bajo": "Stock bajo",
    "critico": "Crítico",
}


def formato_dinero(valor):
    """Decimal("85905.00") o "0.50" → "$85,905.00" o "$0.50". Solo para mostrar."""
    cantidad = Decimal(str(valor)).quantize(Decimal("0.01"))
    return f"${cantidad:,.2f}"


def calcular_estado_stock(cantidad, stock_minimo):
    # RN-16: la misma fórmula del backend. Solo la usa el aviso del diálogo antes de guardar;
    # la tabla y las tarjetas usan el estado_stock que manda la API.
    if cantidad == 0 or cantidad * 2 <= stock_minimo:
        return "critico"
    if cantidad <= stock_minimo:
        return "bajo"
    return "suficiente"
