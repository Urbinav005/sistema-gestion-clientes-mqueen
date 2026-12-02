# Clases ClienteCorto y Cliente: el dueño de los vehículos, tal como lo manda la API.
from dataclasses import dataclass


@dataclass
class ClienteCorto:
    """El cliente que viene dentro de un vehículo o de una cita."""

    id_cliente: int
    nombre: str
    telefono: str
    activo: bool

    @classmethod
    def desde_json(cls, datos):
        return cls(
            id_cliente=int(datos["id_cliente"]),
            nombre=datos["nombre"],
            telefono=datos["telefono"],
            activo=bool(datos.get("activo", True)),
        )


@dataclass
class Cliente:
    id_cliente: int
    nombre: str
    telefono: str
    correo: str | None
    activo: bool
    # Solo cuenta los vehículos activos (lo calcula el backend)
    total_vehiculos: int

    @classmethod
    def desde_json(cls, datos):
        return cls(
            id_cliente=int(datos["id_cliente"]),
            nombre=datos["nombre"],
            telefono=datos["telefono"],
            correo=datos.get("correo"),
            activo=bool(datos["activo"]),
            total_vehiculos=int(datos.get("total_vehiculos", 0)),
        )
