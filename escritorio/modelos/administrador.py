# Clase Administrador: el usuario que inició sesión, tal como lo manda la API.
# Solo lectura: atributos privados con getters y sin setters.


class Administrador:
    def __init__(self, id_admin, nombre, usuario):
        self.__id_admin = int(id_admin)
        self.__nombre = nombre
        self.__usuario = usuario

    @property
    def id_admin(self):
        return self.__id_admin

    @property
    def nombre(self):
        return self.__nombre

    @property
    def usuario(self):
        return self.__usuario

    @classmethod
    def desde_json(cls, datos):
        """Crea un Administrador a partir del diccionario que manda la API."""
        return cls(datos["id_admin"], datos["nombre"], datos["usuario"])
