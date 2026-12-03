# Ventana modal para registrar o editar un vehículo: cliente, placas, marca, modelo, año y kilometraje.
# Si se abre desde un cliente, llega con ese cliente ya elegido.
from PySide6.QtWidgets import QComboBox, QLineEdit

from controladores.validaciones import revisar_vehiculo
from vistas.componentes import DialogoBase


def entero_opcional(texto):
    """Vacío → None; si no, el número entero."""
    limpio = texto.strip()
    return None if limpio == "" else int(limpio)


# HERENCIA: DialogoVehiculo hereda de DialogoBase
class DialogoVehiculo(DialogoBase):
    def __init__(self, cliente_api, vehiculo=None, id_cliente=None, parent=None):
        self.vehiculo = vehiculo
        es_edicion = vehiculo is not None
        super().__init__(
            cliente_api,
            "Editar vehículo" if es_edicion else "Registrar vehículo",
            "Completa los datos del vehículo.",
            parent,
        )
        self.vehiculo_guardado = None

        # RN-12: el cliente se elige de la lista de clientes activos
        self.cliente = QComboBox()
        self.cliente.addItem("Selecciona un cliente", None)
        self.placas = QLineEdit()
        self.placas.setMaxLength(15)
        self.marca = QLineEdit()
        self.marca.setMaxLength(50)
        self.modelo = QLineEdit()
        self.modelo.setMaxLength(50)
        self.anio = QLineEdit()
        self.kilometraje = QLineEdit()

        self.agregar_campo(0, 0, "Cliente", self.cliente, "id_cliente", columnas=2)
        self.agregar_campo(4, 0, "Placas", self.placas, "placas", "Se guardan en mayúsculas.")
        self.agregar_campo(4, 1, "Marca", self.marca, "marca")
        self.agregar_campo(8, 0, "Modelo", self.modelo, "modelo")
        self.agregar_campo(8, 1, "Año", self.anio, "anio", "Opcional.")
        self.agregar_campo(12, 0, "Kilometraje", self.kilometraje, "kilometraje", "Opcional.")
        self.guardar_boton = self.agregar_botones("Guardar vehículo")

        correcto, clientes = self.llamar(self.cliente_api.listar_clientes)
        if correcto:
            for cliente in clientes:
                self.cliente.addItem(cliente.nombre, cliente.id_cliente)

        if es_edicion:
            id_cliente = vehiculo.id_cliente
            self.placas.setText(vehiculo.placas)
            self.marca.setText(vehiculo.marca)
            self.modelo.setText(vehiculo.modelo)
            self.anio.setText("" if vehiculo.anio is None else str(vehiculo.anio))
            self.kilometraje.setText("" if vehiculo.kilometraje is None else str(vehiculo.kilometraje))
        if id_cliente is not None:
            self.cliente.setCurrentIndex(max(self.cliente.findData(id_cliente), 0))

    # POLIMORFISMO: sobrescribe guardar() de DialogoBase
    def guardar(self):
        campos = {
            "id_cliente": self.cliente.currentData(),
            "placas": self.placas.text(),
            "marca": self.marca.text(),
            "modelo": self.modelo.text(),
            "anio": self.anio.text(),
            "kilometraje": self.kilometraje.text(),
        }
        errores = revisar_vehiculo(campos)
        self.mostrar_errores(errores)
        if errores:
            return

        datos = {
            "id_cliente": int(campos["id_cliente"]),
            "placas": campos["placas"],
            "marca": campos["marca"],
            "modelo": campos["modelo"],
            "anio": entero_opcional(campos["anio"]),
            "kilometraje": entero_opcional(campos["kilometraje"]),
        }
        self.guardar_boton.setEnabled(False)
        if self.vehiculo is None:
            correcto, guardado = self.llamar(self.cliente_api.crear_vehiculo, datos)
        else:
            correcto, guardado = self.llamar(self.cliente_api.actualizar_vehiculo, self.vehiculo.id_vehiculo, datos)
        self.guardar_boton.setEnabled(True)
        if correcto:
            self.vehiculo_guardado = guardado
            self.accept()
