# Funciones chicas para mostrar datos: dinero, fechas y horas y el texto de cada nivel de stock.
# No usa PySide6: se puede probar sola. La regla RN-16 vive en el Modelo (Pieza.calcular_estado_stock).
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


# ---------- Fechas ----------
# Solo para mostrar. Las fechas que se mandan a la API se arman en controladores/fechas.py.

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


def lunes_de(dia):
    """El lunes de la semana de ese día (un domingo da el lunes anterior)."""
    return dia - timedelta(days=dia.weekday())
