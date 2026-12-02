# Funciones chicas para mostrar datos: dinero, fechas y horas, texto de cada nivel de stock
# y el cálculo de RN-16 para el aviso del diálogo. No usa PySide6: se puede probar sola.
from datetime import timedelta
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


# ---------- Fechas ----------
# La API manda y recibe las fechas en hora local y sin zona ("2026-12-05T19:30:00").
# Aquí nunca se convierten a otra zona.

# Por weekday(): lunes = 0 … domingo = 6
TEXTO_DIA = ["LUN", "MAR", "MIÉ", "JUE", "VIE", "SÁB", "DOM"]
MESES = [
    "Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
    "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre",
]
MESES_CORTOS = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]


def formato_fecha(fecha):
    """datetime o date → "5 dic 2026"."""
    return f"{fecha.day} {MESES_CORTOS[fecha.month - 1]} {fecha.year}"


def formato_hora(fecha):
    """datetime → "19:30"."""
    return f"{fecha.hour:02d}:{fecha.minute:02d}"


def fecha_hora_para_api(texto_fecha, texto_hora):
    """("2026-12-05", "19:30") → "2026-12-05T19:30:00": se pegan textos, sin zona."""
    return f"{texto_fecha}T{texto_hora}:00"


def fecha_para_api(dia):
    """date → "2026-12-05", para el filtro ?fecha= de la agenda."""
    return dia.isoformat()


def lunes_de(dia):
    """El lunes de la semana de ese día (un domingo da el lunes anterior)."""
    return dia - timedelta(days=dia.weekday())
