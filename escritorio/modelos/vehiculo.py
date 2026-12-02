# Clases VehiculoCorto y Vehiculo. La última visita llega en hora local y sin zona,
# y se guarda como datetime sin zona.
from dataclasses import dataclass
from datetime import datetime

from modelos.cliente import ClienteCorto


def fecha_o_none(texto):
    # "2026-12-05T19:30:00" → datetime sin zona; None se queda en None
    return datetime.fromisoformat(texto) if texto else None


@dataclass
class VehiculoCorto:
    """El vehículo que viene dentro de una cita, con su cliente."""

    id_vehiculo: int
    placas: str
    marca: str
    modelo: str
    anio: int | None
    # RN-12: todo vehículo pertenece a un cliente
    cliente: ClienteCorto

    @classmethod
    def desde_json(cls, datos):
        return cls(
            id_vehiculo=int(datos["id_vehiculo"]),
            placas=datos["placas"],
            marca=datos["marca"],
            modelo=datos["modelo"],
            anio=datos.get("anio"),
            cliente=ClienteCorto.desde_json(datos["cliente"]),
        )


@dataclass
class Vehiculo(VehiculoCorto):
    id_cliente: int
    kilometraje: int | None
    activo: bool
    # Fecha de la cita más reciente En proceso o Terminada (la calcula el backend)
    ultima_visita: datetime | None

    @classmethod
    def desde_json(cls, datos):
        return cls(
            id_vehiculo=int(datos["id_vehiculo"]),
            placas=datos["placas"],
            marca=datos["marca"],
            modelo=datos["modelo"],
            anio=datos.get("anio"),
            cliente=ClienteCorto.desde_json(datos["cliente"]),
            id_cliente=int(datos["id_cliente"]),
            kilometraje=datos.get("kilometraje"),
            activo=bool(datos["activo"]),
            ultima_visita=fecha_o_none(datos.get("ultima_visita")),
        )
