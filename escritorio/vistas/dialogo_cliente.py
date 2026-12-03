# Ventana modal para registrar o editar un cliente (como el mockup 04): nombre, teléfono y correo.
# El formato del teléfono y del correo lo revisa el backend.
from PySide6.QtWidgets import QLineEdit

from controladores.validaciones import revisar_cliente
from vistas.componentes import DialogoBase


# HERENCIA: DialogoCliente hereda de DialogoBase
class DialogoCliente(DialogoBase):
    def __init__(self, cliente_api, cliente=None, parent=None):
        self.cliente = cliente
        es_edicion = cliente is not None
        super().__init__(
            cliente_api,
            "Editar cliente" if es_edicion else "Registrar cliente",
            "Actualiza los datos del cliente." if es_edicion
            else "Completa los datos para dar de alta a un nuevo cliente.",
            parent,
        )
        self.cliente_guardado = None

        self.nombre = QLineEdit()
        self.nombre.setMaxLength(100)
        self.nombre.setPlaceholderText("Ej. Juan Rodríguez")
        self.telefono = QLineEdit()
        self.telefono.setMaxLength(15)
        self.telefono.setPlaceholderText("Ej. 618 000 0000")
        self.correo = QLineEdit()
        self.correo.setMaxLength(100)
        self.correo.setPlaceholderText("Ej. correo@ejemplo.com")

        self.agregar_campo(0, 0, "Nombre completo", self.nombre, "nombre", "Se guarda sin acentos.")
        self.agregar_campo(0, 1, "Teléfono", self.telefono, "telefono")
        self.agregar_campo(4, 0, "Correo electrónico", self.correo, "correo", "Opcional.")

        nota = None if es_edicion else "Después de guardar podrás registrar los vehículos del cliente."
        self.guardar_boton = self.agregar_botones("Guardar cliente", nota)

        if es_edicion:
            self.nombre.setText(cliente.nombre)
            self.telefono.setText(cliente.telefono)
            self.correo.setText(cliente.correo or "")

    # POLIMORFISMO: sobrescribe guardar() de DialogoBase
    def guardar(self):
        campos = {"nombre": self.nombre.text(), "telefono": self.telefono.text()}
        errores = revisar_cliente(campos)
        self.mostrar_errores(errores)
        if errores:
            return

        correo = self.correo.text().strip()
        datos = {
            "nombre": campos["nombre"],
            "telefono": campos["telefono"],
            # El correo es opcional: vacío se manda como None
            "correo": correo or None,
        }
        self.guardar_boton.setEnabled(False)
        if self.cliente is None:
            correcto, guardado = self.llamar(self.cliente_api.crear_cliente, datos)
        else:
            correcto, guardado = self.llamar(self.cliente_api.actualizar_cliente, self.cliente.id_cliente, datos)
        self.guardar_boton.setEnabled(True)
        if correcto:
            self.cliente_guardado = guardado
            self.accept()
