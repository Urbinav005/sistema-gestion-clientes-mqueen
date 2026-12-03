# Clases VehiculoCorto y Vehiculo. Atributos privados; los setters piden placas, marca y modelo,
# y revisan el año y el kilometraje. La última visita llega en hora local y sin zona.
from datetime import datetime

from modelos.cliente import ClienteCorto
from modelos.entidad import Entidad

ANIO_MINIMO = 1950
ANIO_MAXIMO = 2100


def fecha_o_none(texto):
    # "2026-12-05T19:30:00" → datetime sin zona; None se queda en None
    return datetime.fromisoformat(texto) if texto else None


def _texto_obligatorio(valor, mensaje):
    if not isinstance(valor, str) or valor.strip() == "":
        raise ValueError(mensaje)
    return valor


# HERENCIA: VehiculoCorto hereda de Entidad (clase padre abstracta)
class VehiculoCorto(Entidad):
    """El vehículo que viene dentro de una cita, con su cliente."""

    def __init__(self, id_vehiculo, placas, marca, modelo, anio, cliente):
        # El id lo guarda Entidad y no tiene setter: no se puede cambiar
        super().__init__(id_vehiculo)
        self.placas = placas
        self.marca = marca
        self.modelo = modelo
        self.anio = anio
        # RN-12: todo vehículo pertenece a un cliente
        self.__cliente = cliente

    @property
    def id_vehiculo(self):
        return self.id

    @property
    def placas(self):
        return self.__placas

    @placas.setter
    def placas(self, valor):
        self.__placas = _texto_obligatorio(valor, "Las placas son obligatorias")

    @property
    def marca(self):
        return self.__marca

    @marca.setter
    def marca(self, valor):
        self.__marca = _texto_obligatorio(valor, "La marca es obligatoria")

    @property
    def modelo(self):
        return self.__modelo

    @modelo.setter
    def modelo(self, valor):
        self.__modelo = _texto_obligatorio(valor, "El modelo es obligatorio")

    @property
    def anio(self):
        return self.__anio

    @anio.setter
    def anio(self, valor):
        if valor is not None:
            if not isinstance(valor, int) or isinstance(valor, bool) or not (ANIO_MINIMO <= valor <= ANIO_MAXIMO):
                raise ValueError("El año debe estar entre 1950 y 2100")
        self.__anio = valor

    @property
    def cliente(self):
        return self.__cliente

    # POLIMORFISMO: sobrescribe desde_json() de Entidad
    @classmethod
    def desde_json(cls, datos):
        return cls(
            datos["id_vehiculo"],
            datos["placas"],
            datos["marca"],
            datos["modelo"],
            datos.get("anio"),
            ClienteCorto.desde_json(datos["cliente"]),
        )

    # POLIMORFISMO: sobrescribe a_diccionario() de Entidad
    def a_diccionario(self):
        return {"placas": self.placas, "marca": self.marca, "modelo": self.modelo, "anio": self.anio}

    # POLIMORFISMO: sobrescribe describir() de Entidad
    def describir(self):
        return f"{self.placas} · {self.marca} {self.modelo}"


# HERENCIA: Vehiculo hereda de VehiculoCorto (y este de Entidad): herencia de varios niveles
class Vehiculo(VehiculoCorto):
    """Un vehículo completo: lo de VehiculoCorto más su cliente, kilometraje y última visita."""

    def __init__(self, id_vehiculo, placas, marca, modelo, anio, cliente,
                 id_cliente, kilometraje=None, activo=True, ultima_visita=None):
        super().__init__(id_vehiculo, placas, marca, modelo, anio, cliente)
        # RN-12: id_cliente es obligatorio (es atributo propio, no el id del vehículo)
        if id_cliente is None:
            raise ValueError("Selecciona un cliente")
        self.__id_cliente = int(id_cliente)
        self.kilometraje = kilometraje
        # activo y la última visita los decide el backend: solo getters
        self.__activo = bool(activo)
        self.__ultima_visita = ultima_visita

    @property
    def id_cliente(self):
        return self.__id_cliente

    @property
    def kilometraje(self):
        return self.__kilometraje

    @kilometraje.setter
    def kilometraje(self, valor):
        if valor is not None:
            if not isinstance(valor, int) or isinstance(valor, bool) or valor < 0:
                raise ValueError("El kilometraje no puede ser negativo")
        self.__kilometraje = valor

    @property
    def activo(self):
        return self.__activo

    @property
    def ultima_visita(self):
        # Fecha de la cita más reciente En proceso o Terminada (la calcula el backend)
        return self.__ultima_visita

    # POLIMORFISMO: vuelve a sobrescribir desde_json() de VehiculoCorto
    @classmethod
    def desde_json(cls, datos):
        return cls(
            datos["id_vehiculo"],
            datos["placas"],
            datos["marca"],
            datos["modelo"],
            datos.get("anio"),
            ClienteCorto.desde_json(datos["cliente"]),
            datos["id_cliente"],
            datos.get("kilometraje"),
            datos["activo"],
            fecha_o_none(datos.get("ultima_visita")),
        )

    # POLIMORFISMO: vuelve a sobrescribir a_diccionario() de VehiculoCorto (agrega cliente y kilometraje)
    def a_diccionario(self):
        """Lo que se manda a la API al guardar un vehículo."""
        datos = {"id_cliente": self.id_cliente}
        datos.update(super().a_diccionario())
        datos["kilometraje"] = self.kilometraje
        return datos

    # POLIMORFISMO: vuelve a sobrescribir describir() de VehiculoCorto
    def describir(self):
        anio = f" {self.anio}" if self.anio else ""
        duenio = f" (de {self.cliente.nombre})" if self.cliente is not None else ""
        return f"{self.placas} · {self.marca} {self.modelo}{anio}{duenio}"
