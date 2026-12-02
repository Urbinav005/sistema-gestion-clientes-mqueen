# Clases Cita, RenglonTicket y Ticket. El dinero como Decimal y las fechas como datetime
# sin zona (hora local, igual que la API). Los totales los calcula el backend (RN-09).
from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal

from modelos.vehiculo import VehiculoCorto


def decimal_o_none(valor):
    return None if valor is None else Decimal(str(valor))


@dataclass
class Cita:
    id_cita: int
    id_vehiculo: int
    fecha: datetime
    motivo: str
    # RN-06: Pendiente, En proceso, Terminada o Cancelada
    estado: str
    costo_mano_obra: Decimal | None
    vehiculo: VehiculoCorto
    total: Decimal

    @classmethod
    def desde_json(cls, datos):
        return cls(
            id_cita=int(datos["id_cita"]),
            id_vehiculo=int(datos["id_vehiculo"]),
            fecha=datetime.fromisoformat(datos["fecha"]),
            motivo=datos["motivo"],
            estado=datos["estado"],
            costo_mano_obra=decimal_o_none(datos.get("costo_mano_obra")),
            vehiculo=VehiculoCorto.desde_json(datos["vehiculo"]),
            total=Decimal(str(datos["total"])),
        )


@dataclass
class RenglonTicket:
    id_pieza: int
    nombre: str
    cantidad: int
    # RN-08: el precio congelado del renglón, no el del inventario
    precio_unitario: Decimal
    importe: Decimal

    @classmethod
    def desde_json(cls, datos):
        return cls(
            id_pieza=int(datos["id_pieza"]),
            nombre=datos["nombre"],
            cantidad=int(datos["cantidad"]),
            precio_unitario=Decimal(str(datos["precio_unitario"])),
            importe=Decimal(str(datos["importe"])),
        )


@dataclass
class Ticket:
    id_cita: int
    fecha: datetime
    motivo: str
    estado: str
    vehiculo: VehiculoCorto
    renglones: list[RenglonTicket]
    costo_mano_obra: Decimal | None
    subtotal_piezas: Decimal
    total: Decimal
    # RN-02: aviso de stock bajo al agregar una pieza
    aviso: str | None

    @classmethod
    def desde_json(cls, datos):
        return cls(
            id_cita=int(datos["id_cita"]),
            fecha=datetime.fromisoformat(datos["fecha"]),
            motivo=datos["motivo"],
            estado=datos["estado"],
            vehiculo=VehiculoCorto.desde_json(datos["vehiculo"]),
            renglones=[RenglonTicket.desde_json(r) for r in datos["renglones"]],
            costo_mano_obra=decimal_o_none(datos.get("costo_mano_obra")),
            subtotal_piezas=Decimal(str(datos["subtotal_piezas"])),
            total=Decimal(str(datos["total"])),
            aviso=datos.get("aviso"),
        )
