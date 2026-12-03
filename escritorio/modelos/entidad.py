# MODELO · Clase padre abstracta de todas las entidades del taller (cliente, vehículo, pieza y cita).
from abc import ABC, abstractmethod


class Entidad(ABC):
    """Lo que tienen en común todas las entidades: un id y saber describirse."""

    def __init__(self, id_entidad):
        # Privado; None en un registro nuevo. No tiene setter: el id no se cambia
        self.__id = None if id_entidad is None else int(id_entidad)

    @property
    def id(self):
        return self.__id

    @classmethod
    @abstractmethod
    def desde_json(cls, datos):
        """Crea la entidad a partir del diccionario que manda la API."""

    @abstractmethod
    def a_diccionario(self):
        """Arma el diccionario que se manda a la API."""

    @abstractmethod
    def describir(self) -> str:
        """Un texto corto que identifica a la entidad, para avisos y confirmaciones."""

    def __str__(self):
        # POLIMORFISMO: cada hija responde con su propio describir()
        return self.describir()
