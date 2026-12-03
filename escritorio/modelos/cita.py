# Clases Cita, RenglonTicket y Ticket. Atributos privados; los setters de Cita validan el estado
# (RN-06), el motivo, el costo y que la fecha venga en hora local sin zona. Los totales los calcula el backend (RN-09).
from datetime import datetime
from decimal import Decimal

from modelos.entidad import Entidad
from modelos.vehiculo import VehiculoCorto

# RN-06: la única lista de estados de cita del escritorio
ESTADOS_CITA = ("Pendiente", "En proceso", "Terminada", "Cancelada")
FORMATO_FECHA_API = "%Y-%m-%dT%H:%M:%S"
# El Modelo no depende de la Vista: arma su propio texto de fecha
MESES_CORTOS = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]


def decimal_o_none(valor):
    return None if valor is None else Decimal(str(valor))


# HERENCIA: Cita hereda de Entidad (clase padre abstracta)
class Cita(Entidad):
    def __init__(self, id_cita, id_vehiculo, fecha, motivo, estado="Pendiente",
                 costo_mano_obra=None, vehiculo=None, total=None):
        # Los ids no tienen setter: no se pueden cambiar (el de la cita lo guarda Entidad)
        super().__init__(id_cita)
        self.__id_vehiculo = None if id_vehiculo is None else int(id_vehiculo)
        self.fecha = fecha
        self.motivo = motivo
        self.estado = estado
        self.costo_mano_obra = costo_mano_obra
        self.__vehiculo = vehiculo
        # RN-09: el total lo calcula el backend; solo tiene getter
        self.__total = total

    @property
    def id_cita(self):
        return self.id

    @property
    def id_vehiculo(self):
        return self.__id_vehiculo

    @property
    def fecha(self):
        return self.__fecha

    @fecha.setter
    def fecha(self, valor):
        # La fecha va en hora local y sin zona, igual que en la API
        if not isinstance(valor, datetime) or valor.tzinfo is not None:
            raise ValueError("La fecha debe estar en hora local")
        self.__fecha = valor

    @property
    def motivo(self):
        return self.__motivo

    @motivo.setter
    def motivo(self, valor):
        if not isinstance(valor, str) or valor.strip() == "":
            raise ValueError("El motivo es obligatorio")
        self.__motivo = valor

    @property
    def estado(self):
        return self.__estado

    @estado.setter
    def estado(self, valor):
        # RN-06: solo Pendiente, En proceso, Terminada o Cancelada
        if valor not in ESTADOS_CITA:
            raise ValueError("Estado de cita no válido")
        self.__estado = valor

    @property
    def costo_mano_obra(self):
        return self.__costo_mano_obra

    @costo_mano_obra.setter
    def costo_mano_obra(self, valor):
        if valor is not None and (not isinstance(valor, Decimal) or not valor.is_finite() or valor < 0):
            raise ValueError("El costo de mano de obra no puede ser negativo")
        self.__costo_mano_obra = valor

    @property
    def vehiculo(self):
        return self.__vehiculo

    @property
    def total(self):
        return self.__total

    # POLIMORFISMO: sobrescribe desde_json() de Entidad
    @classmethod
    def desde_json(cls, datos):
        return cls(
            datos["id_cita"],
            datos["id_vehiculo"],
            datetime.fromisoformat(datos["fecha"]),
            datos["motivo"],
            datos["estado"],
            decimal_o_none(datos.get("costo_mano_obra")),
            VehiculoCorto.desde_json(datos["vehiculo"]),
            Decimal(str(datos["total"])),
        )

    # POLIMORFISMO: sobrescribe a_diccionario() de Entidad
    def a_diccionario(self):
        """Lo que se manda a la API: fecha sin zona y costo como texto. id_vehiculo solo al crear."""
        datos = {
            "fecha": self.fecha.strftime(FORMATO_FECHA_API),
            "motivo": self.motivo,
            "costo_mano_obra": str(self.costo_mano_obra if self.costo_mano_obra is not None else Decimal("0")),
        }
        if self.id_vehiculo is not None:
            datos["id_vehiculo"] = self.id_vehiculo
        return datos

    # POLIMORFISMO: sobrescribe describir() de Entidad
    def describir(self):
        f = self.fecha
        cuando = f"{f.day} {MESES_CORTOS[f.month - 1]} {f.year} {f.hour:02d}:{f.minute:02d}"
        numero = f"Cita #{self.id_cita}" if self.id_cita is not None else "Cita nueva"
        return f"{numero} · {cuando} · {self.estado}"


class RenglonTicket:
    """Una pieza usada en la cita. Solo lectura."""

    def __init__(self, id_pieza, nombre, cantidad, precio_unitario, importe):
        self.__id_pieza = int(id_pieza)
        self.__nombre = nombre
        self.__cantidad = int(cantidad)
        # RN-08: el precio congelado del renglón, no el del inventario
        self.__precio_unitario = precio_unitario
        self.__importe = importe

    @property
    def id_pieza(self):
        return self.__id_pieza

    @property
    def nombre(self):
        return self.__nombre

    @property
    def cantidad(self):
        return self.__cantidad

    @property
    def precio_unitario(self):
        return self.__precio_unitario

    @property
    def importe(self):
        return self.__importe

    @classmethod
    def desde_json(cls, datos):
        return cls(
            datos["id_pieza"],
            datos["nombre"],
            datos["cantidad"],
            Decimal(str(datos["precio_unitario"])),
            Decimal(str(datos["importe"])),
        )


class Ticket:
    """El ticket de una cita con sus renglones y totales. Solo lectura: lo arma el backend."""

    def __init__(self, id_cita, fecha, motivo, estado, vehiculo, renglones,
                 costo_mano_obra, subtotal_piezas, total, aviso=None):
        self.__id_cita = int(id_cita)
        self.__fecha = fecha
        self.__motivo = motivo
        self.__estado = estado
        self.__vehiculo = vehiculo
        self.__renglones = list(renglones)
        self.__costo_mano_obra = costo_mano_obra
        self.__subtotal_piezas = subtotal_piezas
        self.__total = total
        # RN-02: aviso de stock bajo al agregar una pieza
        self.__aviso = aviso

    @property
    def id_cita(self):
        return self.__id_cita

    @property
    def fecha(self):
        return self.__fecha

    @property
    def motivo(self):
        return self.__motivo

    @property
    def estado(self):
        return self.__estado

    @property
    def vehiculo(self):
        return self.__vehiculo

    @property
    def renglones(self):
        # Se entrega una copia: la lista interna no se puede cambiar desde fuera
        return list(self.__renglones)

    @property
    def costo_mano_obra(self):
        return self.__costo_mano_obra

    @property
    def subtotal_piezas(self):
        return self.__subtotal_piezas

    @property
    def total(self):
        return self.__total

    @property
    def aviso(self):
        return self.__aviso

    @classmethod
    def desde_json(cls, datos):
        return cls(
            datos["id_cita"],
            datetime.fromisoformat(datos["fecha"]),
            datos["motivo"],
            datos["estado"],
            VehiculoCorto.desde_json(datos["vehiculo"]),
            [RenglonTicket.desde_json(r) for r in datos["renglones"]],
            decimal_o_none(datos.get("costo_mano_obra")),
            Decimal(str(datos["subtotal_piezas"])),
            Decimal(str(datos["total"])),
            datos.get("aviso"),
        )
