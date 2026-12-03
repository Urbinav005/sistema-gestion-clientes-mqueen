# Directorio de clientes (como el mockup 03): buscador, alta, edición, baja lógica y, con
# "Mostrar dados de baja", reactivación. Desde aquí se ven y se agregan sus vehículos.
from PySide6.QtCore import QTimer, Signal
from PySide6.QtWidgets import QCheckBox, QDialog, QFrame, QHBoxLayout, QLabel, QLineEdit, QMessageBox, QVBoxLayout, QWidget

from vistas.componentes import (
    Mensaje,
    boton,
    celda_botones,
    celda_texto,
    crear_tabla,
    ejecutar_con_espera,
    titulo_pagina,
)
from vistas.dialogo_cliente import DialogoCliente
from vistas.dialogo_vehiculo import DialogoVehiculo

# Espera desde la última tecla antes de buscar
ESPERA_BUSQUEDA = 300


def texto_vehiculos(numero):
    if numero == 0:
        return "Sin vehículos"
    return f"{numero} {'vehículo' if numero == 1 else 'vehículos'}"


class PantallaClientes(QWidget):
    # La ventana principal cambia a Vehículos filtrada por este cliente
    ver_vehiculos_de = Signal(int, str)

    def __init__(self, controladores, parent=None):
        super().__init__(parent)
        self.controladores = controladores
        self.clientes = []

        nuevo = boton("+ Nuevo cliente", "BotonPrincipal", self.nuevo)

        self.buscador = QLineEdit()
        self.buscador.setPlaceholderText("Buscar por nombre o teléfono")
        self.buscador.setClearButtonEnabled(True)
        self.buscador.setMaximumWidth(420)
        self.ver_inactivos = QCheckBox("Mostrar dados de baja")
        filtros = QHBoxLayout()
        filtros.addWidget(self.buscador, 1)
        filtros.addWidget(self.ver_inactivos)
        filtros.addStretch(1)

        # La búsqueda espera 300 ms; la casilla pide la lista de inmediato
        self.temporizador = QTimer(self)
        self.temporizador.setSingleShot(True)
        self.temporizador.setInterval(ESPERA_BUSQUEDA)
        self.temporizador.timeout.connect(self.cargar)
        self.buscador.textChanged.connect(self.temporizador.start)
        self.ver_inactivos.toggled.connect(self.cargar)

        self.mensaje = Mensaje()

        titulo_tabla = QLabel("Directorio de clientes")
        titulo_tabla.setObjectName("TituloTarjeta")
        self.tabla = crear_tabla(["Cliente", "Teléfono", "Correo", "Vehículos", "Acciones"])
        self.tabla.cellDoubleClicked.connect(self._doble_clic)
        self.vacio = QLabel()
        self.vacio.setObjectName("TextoGris")
        self.vacio.hide()
        tarjeta = QFrame()
        tarjeta.setObjectName("Tarjeta")
        diseno_tarjeta = QVBoxLayout(tarjeta)
        diseno_tarjeta.setContentsMargins(18, 16, 18, 16)
        diseno_tarjeta.addWidget(titulo_tabla)
        diseno_tarjeta.addWidget(self.vacio)
        diseno_tarjeta.addWidget(self.tabla, 1)

        diseno = QVBoxLayout(self)
        diseno.setContentsMargins(28, 24, 28, 24)
        diseno.setSpacing(16)
        diseno.addLayout(titulo_pagina(
            "Clientes", "Consulta y administra la información de los clientes del taller.", nuevo
        ))
        diseno.addLayout(filtros)
        diseno.addWidget(self.mensaje)
        diseno.addWidget(tarjeta, 1)

    # ---------- Carga ----------

    def showEvent(self, evento):
        super().showEvent(evento)
        if not evento.spontaneous():
            self.cargar()

    def cargar(self):
        # La búsqueda la resuelve el backend
        buscar = self.buscador.text()
        resultado = ejecutar_con_espera(
            self.controladores.clientes.listar, self.mensaje, buscar, self.ver_inactivos.isChecked()
        )
        if not resultado.exito:
            return False
        clientes = resultado.dato
        if self.mensaje.tipo == "error":
            self.mensaje.mostrar("error", "")
        self.clientes = clientes
        self._llenar_tabla(buscar.strip() != "")
        return True

    def _llenar_tabla(self, hay_busqueda):
        self.vacio.setText(
            "No hay clientes que coincidan con la búsqueda." if hay_busqueda else "Aún no hay clientes registrados."
        )
        self.vacio.setVisible(not self.clientes)
        self.tabla.setVisible(bool(self.clientes))
        self.tabla.setRowCount(len(self.clientes))
        for fila, cliente in enumerate(self.clientes):
            nombre = cliente.nombre if cliente.activo else f"{cliente.nombre}   (Dado de baja)"
            self.tabla.setItem(fila, 0, celda_texto(nombre, negritas=True))
            self.tabla.setItem(fila, 1, celda_texto(cliente.telefono))
            self.tabla.setItem(fila, 2, celda_texto(cliente.correo or "—"))
            self.tabla.setItem(fila, 3, celda_texto(texto_vehiculos(cliente.total_vehiculos)))
            self.tabla.setCellWidget(fila, 4, celda_botones(self._acciones(cliente)))

    def _acciones(self, cliente):
        if not cliente.activo:
            return [("Reactivar", "BotonEnlace", lambda _=False, c=cliente: self.reactivar(c))]
        return [
            ("Vehículos", "BotonEnlace", lambda _=False, c=cliente: self.ver_vehiculos_de.emit(c.id_cliente, c.nombre)),
            ("Agregar vehículo", "BotonEnlace", lambda _=False, c=cliente: self.agregar_vehiculo(c)),
            ("Editar", "BotonEnlace", lambda _=False, c=cliente: self.editar(c)),
            ("Dar de baja", "BotonPeligro", lambda _=False, c=cliente: self.dar_de_baja(c)),
        ]

    def _doble_clic(self, fila, _columna):
        cliente = self.clientes[fila]
        if cliente.activo:
            self.editar(cliente)

    # ---------- Acciones ----------

    def _recargar_con(self, aviso):
        # El aviso de éxito solo se muestra si la recarga salió bien
        if self.cargar():
            self.mensaje.mostrar("exito", aviso)

    def nuevo(self):
        dialogo = DialogoCliente(self.controladores, parent=self)
        if dialogo.exec() == QDialog.DialogCode.Accepted:
            self._recargar_con(dialogo.mensaje_exito)

    def editar(self, cliente):
        dialogo = DialogoCliente(self.controladores, cliente, self)
        if dialogo.exec() == QDialog.DialogCode.Accepted:
            self._recargar_con(dialogo.mensaje_exito)

    def agregar_vehiculo(self, cliente):
        dialogo = DialogoVehiculo(self.controladores, id_cliente=cliente.id_cliente, parent=self)
        if dialogo.exec() == QDialog.DialogCode.Accepted:
            self._recargar_con(dialogo.mensaje_exito)

    def dar_de_baja(self, cliente):
        clientes = self.controladores.clientes
        if QMessageBox.question(self, "Dar de baja", clientes.confirmacion_baja(cliente)) != QMessageBox.StandardButton.Yes:
            return
        # 409: el cliente tiene citas pendientes o en proceso
        resultado = ejecutar_con_espera(clientes.dar_de_baja, self.mensaje, cliente)
        if resultado.exito:
            self._recargar_con(resultado.mensaje)

    def reactivar(self, cliente):
        resultado = ejecutar_con_espera(self.controladores.clientes.reactivar, self.mensaje, cliente)
        if resultado.exito:
            self._recargar_con(resultado.mensaje)
