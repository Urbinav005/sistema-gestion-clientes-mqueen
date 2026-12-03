# Clase ResumenGeneral: los conteos de la pantalla de inicio, las próximas citas de hoy
# y las alertas de inventario. Solo lectura: todo lo calcula el backend.
from datetime import date

from modelos.cita import Cita
from modelos.pieza import Pieza


class ResumenGeneral:
    def __init__(self, fecha, vehiculos_en_taller, citas_hoy, citas_hoy_pendientes, clientes_registrados,
                 clientes_nuevos_mes, stock_bajo, stock_critico, proximas_citas, alertas_inventario):
        self.__fecha = fecha
        self.__vehiculos_en_taller = int(vehiculos_en_taller)
        self.__citas_hoy = int(citas_hoy)
        self.__citas_hoy_pendientes = int(citas_hoy_pendientes)
        self.__clientes_registrados = int(clientes_registrados)
        self.__clientes_nuevos_mes = int(clientes_nuevos_mes)
        self.__stock_bajo = int(stock_bajo)
        self.__stock_critico = int(stock_critico)
        self.__proximas_citas = list(proximas_citas)
        self.__alertas_inventario = list(alertas_inventario)

    @property
    def fecha(self):
        return self.__fecha

    @property
    def vehiculos_en_taller(self):
        return self.__vehiculos_en_taller

    @property
    def citas_hoy(self):
        return self.__citas_hoy

    @property
    def citas_hoy_pendientes(self):
        return self.__citas_hoy_pendientes

    @property
    def clientes_registrados(self):
        return self.__clientes_registrados

    @property
    def clientes_nuevos_mes(self):
        return self.__clientes_nuevos_mes

    @property
    def stock_bajo(self):
        return self.__stock_bajo

    @property
    def stock_critico(self):
        return self.__stock_critico

    @property
    def proximas_citas(self):
        return list(self.__proximas_citas)

    @property
    def alertas_inventario(self):
        return list(self.__alertas_inventario)

    @classmethod
    def desde_json(cls, datos):
        return cls(
            date.fromisoformat(datos["fecha"]),
            datos["vehiculos_en_taller"],
            datos["citas_hoy"],
            datos["citas_hoy_pendientes"],
            datos["clientes_registrados"],
            datos["clientes_nuevos_mes"],
            datos["stock_bajo"],
            datos["stock_critico"],
            [Cita.desde_json(c) for c in datos["proximas_citas"]],
            [Pieza.desde_json(p) for p in datos["alertas_inventario"]],
        )
