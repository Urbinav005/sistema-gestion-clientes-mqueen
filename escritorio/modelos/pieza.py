# Clases Pieza y ResumenInventario: una refacción y los totales del inventario.
# Atributos privados; los setters validan RN-03 y RN-04. El dinero es Decimal, nunca float.
from decimal import Decimal

from modelos.entidad import Entidad


def _entero(valor):
    """True si es un int de verdad (bool no cuenta)."""
    return isinstance(valor, int) and not isinstance(valor, bool)


# HERENCIA: Pieza hereda de Entidad (clase padre abstracta)
class Pieza(Entidad):
    def __init__(self, id_pieza, nombre, descripcion, cantidad, stock_minimo, precio_unitario, estado_stock=None):
        # El id lo guarda Entidad y no tiene setter: no se puede cambiar
        super().__init__(id_pieza)
        # Se asigna a través de los setters para que también validen al crear
        self.nombre = nombre
        self.descripcion = descripcion
        self.cantidad = cantidad
        self.stock_minimo = stock_minimo
        self.precio_unitario = precio_unitario
        # RN-16: el nivel lo calcula el backend; solo tiene getter
        self.__estado_stock = estado_stock

    # ---------- Getters y setters ----------

    @property
    def id_pieza(self):
        return self.id

    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, valor):
        if not isinstance(valor, str) or valor.strip() == "":
            raise ValueError("El nombre es obligatorio")
        self.__nombre = valor

    @property
    def descripcion(self):
        return self.__descripcion

    @descripcion.setter
    def descripcion(self, valor):
        # Libre: texto o None
        self.__descripcion = valor

    @property
    def cantidad(self):
        return self.__cantidad

    @cantidad.setter
    def cantidad(self, valor):
        # RN-04: la cantidad no puede ser negativa
        if not _entero(valor) or valor < 0:
            raise ValueError("La cantidad no puede ser negativa")
        self.__cantidad = valor

    @property
    def stock_minimo(self):
        return self.__stock_minimo

    @stock_minimo.setter
    def stock_minimo(self, valor):
        # RN-04: el stock mínimo no puede ser negativo
        if not _entero(valor) or valor < 0:
            raise ValueError("El stock mínimo no puede ser negativo")
        self.__stock_minimo = valor

    @property
    def precio_unitario(self):
        return self.__precio_unitario

    @precio_unitario.setter
    def precio_unitario(self, valor):
        # RN-03: el precio debe ser mayor a 0
        if not isinstance(valor, Decimal) or not valor.is_finite() or valor <= 0:
            raise ValueError("El precio debe ser mayor a 0")
        self.__precio_unitario = valor

    @property
    def estado_stock(self):
        return self.__estado_stock

    # ---------- Reglas ----------

    @staticmethod
    def calcular_estado_stock(cantidad, stock_minimo):
        # RN-16: la misma fórmula del backend. Solo la usa el aviso del diálogo antes de guardar;
        # la tabla y las tarjetas usan el estado_stock que manda la API.
        if cantidad == 0 or cantidad * 2 <= stock_minimo:
            return "critico"
        if cantidad <= stock_minimo:
            return "bajo"
        return "suficiente"

    # ---------- Conversión ----------

    # POLIMORFISMO: sobrescribe desde_json() de Entidad
    @classmethod
    def desde_json(cls, datos):
        """Crea una Pieza a partir del diccionario que manda la API."""
        return cls(
            datos["id_pieza"],
            datos["nombre"],
            datos.get("descripcion"),
            int(datos["cantidad"]),
            int(datos["stock_minimo"]),
            Decimal(str(datos["precio_unitario"])),
            datos.get("estado_stock"),
        )

    # POLIMORFISMO: sobrescribe a_diccionario() de Entidad
    def a_diccionario(self):
        """Lo que se manda a la API: el precio va como texto, nunca como float."""
        return {
            "nombre": self.nombre,
            "descripcion": self.descripcion,
            "cantidad": self.cantidad,
            "stock_minimo": self.stock_minimo,
            "precio_unitario": str(self.precio_unitario),
        }

    # POLIMORFISMO: sobrescribe describir() de Entidad
    def describir(self):
        unidad = "pieza" if self.cantidad == 1 else "piezas"
        return f"{self.nombre} ({self.cantidad} {unidad})"


class ResumenInventario:
    """Totales del inventario. Solo lectura: los calcula el backend."""

    def __init__(self, total_piezas, suficiente, bajo, critico, valor_inventario):
        self.__total_piezas = int(total_piezas)
        self.__suficiente = int(suficiente)
        self.__bajo = int(bajo)
        self.__critico = int(critico)
        # RN-05: valor del inventario, calculado por el backend
        self.__valor_inventario = valor_inventario

    @property
    def total_piezas(self):
        return self.__total_piezas

    @property
    def suficiente(self):
        return self.__suficiente

    @property
    def bajo(self):
        return self.__bajo

    @property
    def critico(self):
        return self.__critico

    @property
    def valor_inventario(self):
        return self.__valor_inventario

    @classmethod
    def desde_json(cls, datos):
        """Crea un ResumenInventario a partir del diccionario que manda la API."""
        return cls(
            datos["total_piezas"],
            datos["suficiente"],
            datos["bajo"],
            datos["critico"],
            Decimal(str(datos["valor_inventario"])),
        )
