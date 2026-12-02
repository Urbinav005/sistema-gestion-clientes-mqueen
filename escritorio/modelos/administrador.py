# Clase Administrador: el usuario que inició sesión, tal como lo manda la API.
from dataclasses import dataclass


@dataclass
class Administrador:
    id_admin: int
    nombre: str
    usuario: str

    @classmethod
    def desde_json(cls, datos):
        """Crea un Administrador a partir del diccionario que manda la API."""
        return cls(
            id_admin=int(datos["id_admin"]),
            nombre=datos["nombre"],
            usuario=datos["usuario"],
        )
