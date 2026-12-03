# Ventana modal para registrar o editar un vehículo: cliente, placas, marca, modelo, año y kilometraje.
# Si se abre desde un cliente, llega con ese cliente ya elegido.
from PySide6.QtWidgets import QComboBox, QLineEdit

from vistas.componentes import DialogoBase


# HERENCIA: DialogoVehiculo hereda de DialogoBase
class DialogoVehiculo(DialogoBase):
    def __init__(self, controladores, vehiculo=None, id_cliente=None, parent=None):
        self.vehiculo = vehiculo
        es_edicion = vehiculo is not None
        super().__init__(
            controladores,
            "Editar vehículo" if es_edicion else "Registrar vehículo",
            "Completa los datos del vehículo.",
            parent,
        )
        self.vehiculo_guardado = None
        self.mensaje_exito = ""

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

        resultado = self.llamar(self.controladores.clientes.listar_activos)
        if resultado.exito:
            for cliente in resultado.dato:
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
        # Solo textos de los controles (y el id del cliente elegido): el controlador valida y guarda
        campos = {
            "id_cliente": self.cliente.currentData(),
            "placas": self.placas.text(),
            "marca": self.marca.text(),
            "modelo": self.modelo.text(),
            "anio": self.anio.text(),
            "kilometraje": self.kilometraje.text(),
        }
        id_vehiculo = None if self.vehiculo is None else self.vehiculo.id_vehiculo
        self.guardar_boton.setEnabled(False)
        resultado = self.llamar(self.controladores.vehiculos.guardar_vehiculo, campos, id_vehiculo)
        self.guardar_boton.setEnabled(True)
        if resultado.exito:
            self.vehiculo_guardado = resultado.dato
            self.mensaje_exito = resultado.mensaje
            self.accept()
