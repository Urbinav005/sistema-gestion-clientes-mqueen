# Clases Pieza y ResumenInventario: una refacción y los totales del inventario.
# El dinero llega como texto ("95.50") y se convierte a Decimal, nunca a float.
from dataclasses import dataclass
from decimal import Decimal


@dataclass
class Pieza:
    id_pieza: int
    nombre: str
    descripcion: str | None
    cantidad: int
    stock_minimo: int
    precio_unitario: Decimal
    # RN-16: el nivel lo calcula el backend; aquí solo se guarda
    estado_stock: str

    @classmethod
    def desde_json(cls, datos):
        """Crea una Pieza a partir del diccionario que manda la API."""
        return cls(
            id_pieza=int(datos["id_pieza"]),
            nombre=datos["nombre"],
            descripcion=datos.get("descripcion"),
            cantidad=int(datos["cantidad"]),
            stock_minimo=int(datos["stock_minimo"]),
            precio_unitario=Decimal(str(datos["precio_unitario"])),
            estado_stock=datos["estado_stock"],
        )


@dataclass
class ResumenInventario:
    total_piezas: int
    suficiente: int
    bajo: int
    critico: int
    # RN-05: valor del inventario, calculado por el backend
    valor_inventario: Decimal

    @classmethod
    def desde_json(cls, datos):
        """Crea un ResumenInventario a partir del diccionario que manda la API."""
        return cls(
            total_piezas=int(datos["total_piezas"]),
            suficiente=int(datos["suficiente"]),
            bajo=int(datos["bajo"]),
            critico=int(datos["critico"]),
            valor_inventario=Decimal(str(datos["valor_inventario"])),
        )
