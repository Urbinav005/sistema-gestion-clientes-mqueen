# CONTROLADOR · Fechas para la API: siempre en hora local y sin zona ("2026-12-05T19:30:00").
# Nunca se convierten a otra zona (nada de astimezone, utcnow ni "Z").
from datetime import datetime


def fecha_hora_para_api(texto_fecha, texto_hora):
    """("2026-12-05", "19:30") → "2026-12-05T19:30:00": se pegan textos, sin zona."""
    return f"{texto_fecha}T{texto_hora}:00"


def fecha_para_api(dia):
    """date → "2026-12-05", para el filtro ?fecha= de la agenda."""
    return dia.isoformat()


def armar_fecha(texto_fecha, texto_hora):
    """("2026-12-05", "19:30") → datetime sin zona, para el modelo Cita."""
    return datetime.fromisoformat(fecha_hora_para_api(texto_fecha, texto_hora))
