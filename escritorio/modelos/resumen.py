# Clase ResumenGeneral: los conteos de la pantalla de inicio, las próximas citas de hoy
# y las alertas de inventario. Todo lo calcula el backend.
from dataclasses import dataclass
from datetime import date

from modelos.cita import Cita
from modelos.pieza import Pieza


@dataclass
class ResumenGeneral:
    fecha: date
    vehiculos_en_taller: int
    citas_hoy: int
    citas_hoy_pendientes: int
    clientes_registrados: int
    clientes_nuevos_mes: int
    stock_bajo: int
    stock_critico: int
    proximas_citas: list[Cita]
    alertas_inventario: list[Pieza]

    @classmethod
    def desde_json(cls, datos):
        return cls(
            fecha=date.fromisoformat(datos["fecha"]),
            vehiculos_en_taller=int(datos["vehiculos_en_taller"]),
            citas_hoy=int(datos["citas_hoy"]),
            citas_hoy_pendientes=int(datos["citas_hoy_pendientes"]),
            clientes_registrados=int(datos["clientes_registrados"]),
            clientes_nuevos_mes=int(datos["clientes_nuevos_mes"]),
            stock_bajo=int(datos["stock_bajo"]),
            stock_critico=int(datos["stock_critico"]),
            proximas_citas=[Cita.desde_json(c) for c in datos["proximas_citas"]],
            alertas_inventario=[Pieza.desde_json(p) for p in datos["alertas_inventario"]],
        )
