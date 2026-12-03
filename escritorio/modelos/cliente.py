# Clases ClienteCorto y Cliente: el dueño de los vehículos, tal como lo manda la API.
# Atributos privados; los setters piden nombre y teléfono.


class ClienteCorto:
    """El cliente que viene dentro de un vehículo o de una cita."""

    def __init__(self, id_cliente, nombre, telefono, activo=True):
        # El id no tiene setter: no se puede cambiar
        self.__id_cliente = None if id_cliente is None else int(id_cliente)
        self.nombre = nombre
        self.telefono = telefono
        # activo lo cambia el backend (baja y reactivación); aquí solo se lee
        self.__activo = bool(activo)

    @property
    def id_cliente(self):
        return self.__id_cliente

    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, valor):
        if not isinstance(valor, str) or valor.strip() == "":
            raise ValueError("El nombre es obligatorio")
        self.__nombre = valor

    @property
    def telefono(self):
        return self.__telefono

    @telefono.setter
    def telefono(self, valor):
        if not isinstance(valor, str) or valor.strip() == "":
            raise ValueError("El teléfono es obligatorio")
        self.__telefono = valor

    @property
    def activo(self):
        return self.__activo

    @classmethod
    def desde_json(cls, datos):
        return cls(datos["id_cliente"], datos["nombre"], datos["telefono"], datos.get("activo", True))


class Cliente(ClienteCorto):
    """Un cliente completo: lo de ClienteCorto más el correo y cuántos vehículos tiene."""

    def __init__(self, id_cliente, nombre, telefono, correo, activo=True, total_vehiculos=0):
        super().__init__(id_cliente, nombre, telefono, activo)
        self.correo = correo
        # Solo cuenta los vehículos activos (lo calcula el backend)
        self.__total_vehiculos = int(total_vehiculos)

    @property
    def correo(self):
        return self.__correo

    @correo.setter
    def correo(self, valor):
        # Texto o None; el formato lo revisa el backend. Vacío se guarda como None
        self.__correo = valor.strip() or None if isinstance(valor, str) else valor

    @property
    def total_vehiculos(self):
        return self.__total_vehiculos

    @classmethod
    def desde_json(cls, datos):
        return cls(
            datos["id_cliente"],
            datos["nombre"],
            datos["telefono"],
            datos.get("correo"),
            datos["activo"],
            datos.get("total_vehiculos", 0),
        )

    def a_diccionario(self):
        """Lo que se manda a la API al guardar un cliente."""
        return {"nombre": self.nombre, "telefono": self.telefono, "correo": self.correo}
