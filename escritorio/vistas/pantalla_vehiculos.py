# Vehículos registrados (como el mockup 07): buscador por placa, modelo o cliente, filtro por
# cliente, historial, edición, baja lógica y, con "Mostrar dados de baja", reactivación.
from PySide6.QtCore import QTimer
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
from vistas.dialogo_historial import DialogoHistorial
from vistas.dialogo_vehiculo import DialogoVehiculo
from vistas.formato import formato_fecha

# Espera desde la última tecla antes de buscar
ESPERA_BUSQUEDA = 300


class PantallaVehiculos(QWidget):
    def __init__(self, controladores, parent=None):
        super().__init__(parent)
        self.controladores = controladores
        self.vehiculos = []
        # Filtro por cliente (None = todos)
        self.id_cliente = None

        registrar = boton("+ Registrar vehículo", "BotonPrincipal", self.registrar)

        self.buscador = QLineEdit()
        self.buscador.setPlaceholderText("Buscar placa, modelo o cliente")
        self.buscador.setClearButtonEnabled(True)
        self.buscador.setMaximumWidth(420)
        self.ver_inactivos = QCheckBox("Mostrar dados de baja")
        filtros = QHBoxLayout()
        filtros.addWidget(self.buscador, 1)
        filtros.addWidget(self.ver_inactivos)
        filtros.addStretch(1)

        self.temporizador = QTimer(self)
        self.temporizador.setSingleShot(True)
        self.temporizador.setInterval(ESPERA_BUSQUEDA)
        self.temporizador.timeout.connect(self.cargar)
        self.buscador.textChanged.connect(self.temporizador.start)
        self.ver_inactivos.toggled.connect(self.cargar)

        self.mensaje = Mensaje()

        # "Vehículos de <nombre>" con "Ver todos", solo cuando hay filtro por cliente
        self.texto_filtro = QLabel()
        self.texto_filtro.setObjectName("Etiqueta")
        self.ver_todos = boton("Ver todos", "BotonEnlace", self.quitar_filtro)
        self.barra_filtro = QWidget()
        diseno_filtro = QHBoxLayout(self.barra_filtro)
        diseno_filtro.setContentsMargins(0, 0, 0, 0)
        diseno_filtro.addWidget(self.texto_filtro)
        diseno_filtro.addWidget(self.ver_todos)
        diseno_filtro.addStretch(1)
        self.barra_filtro.hide()

        titulo_tabla = QLabel("Vehículos registrados")
        titulo_tabla.setObjectName("TituloTarjeta")
        self.tabla = crear_tabla(["Vehículo", "Año", "Placa", "Propietario", "Última visita", "Acciones"])
        self.tabla.cellDoubleClicked.connect(lambda fila, _c: self.historial(self.vehiculos[fila]))
        self.vacio = QLabel()
        self.vacio.setObjectName("TextoGris")
        self.vacio.hide()
        tarjeta = QFrame()
        tarjeta.setObjectName("Tarjeta")
        diseno_tarjeta = QVBoxLayout(tarjeta)
        diseno_tarjeta.setContentsMargins(18, 16, 18, 16)
        diseno_tarjeta.addWidget(titulo_tabla)
        diseno_tarjeta.addWidget(self.barra_filtro)
        diseno_tarjeta.addWidget(self.vacio)
        diseno_tarjeta.addWidget(self.tabla, 1)

        diseno = QVBoxLayout(self)
        diseno.setContentsMargins(28, 24, 28, 24)
        diseno.setSpacing(16)
        diseno.addLayout(titulo_pagina("Vehículos", "Consulta los vehículos registrados y su propietario.", registrar))
        diseno.addLayout(filtros)
        diseno.addWidget(self.mensaje)
        diseno.addWidget(tarjeta, 1)

    # ---------- Filtro por cliente ----------

    def filtrar_por_cliente(self, id_cliente, nombre):
        self.id_cliente = id_cliente
        self.texto_filtro.setText(f"Vehículos de {nombre}")
        self.barra_filtro.show()
        if self.isVisible():
            self.cargar()

    def quitar_filtro(self):
        self.id_cliente = None
        self.barra_filtro.hide()
        self.cargar()

    # ---------- Carga ----------

    def showEvent(self, evento):
        super().showEvent(evento)
        if not evento.spontaneous():
            self.cargar()

    def cargar(self):
        # La búsqueda y el filtro por cliente los resuelve el backend
        buscar = self.buscador.text()
        resultado = ejecutar_con_espera(
            self.controladores.vehiculos.listar, self.mensaje, buscar, self.id_cliente, self.ver_inactivos.isChecked()
        )
        if not resultado.exito:
            return False
        vehiculos = resultado.dato
        if self.mensaje.tipo == "error":
            self.mensaje.mostrar("error", "")
        self.vehiculos = vehiculos
        self._llenar_tabla(buscar.strip() != "")
        return True

    def _texto_vacio(self, hay_busqueda):
        if self.id_cliente is not None:
            if hay_busqueda:
                return "No hay vehículos de este cliente que coincidan con la búsqueda."
            return "Este cliente no tiene vehículos registrados."
        if hay_busqueda:
            return "No hay vehículos que coincidan con la búsqueda."
        return "Aún no hay vehículos registrados."

    def _llenar_tabla(self, hay_busqueda):
        self.vacio.setText(self._texto_vacio(hay_busqueda))
        self.vacio.setVisible(not self.vehiculos)
        self.tabla.setVisible(bool(self.vehiculos))
        self.tabla.setRowCount(len(self.vehiculos))
        for fila, vehiculo in enumerate(self.vehiculos):
            # Un vehículo está de baja si él o su cliente lo están
            de_baja = not vehiculo.activo or not vehiculo.cliente.activo
            nombre = f"{vehiculo.marca} {vehiculo.modelo}"
            if de_baja:
                nombre += "   (Dado de baja)"
            visita = formato_fecha(vehiculo.ultima_visita) if vehiculo.ultima_visita else "Sin visitas"
            self.tabla.setItem(fila, 0, celda_texto(nombre, negritas=True))
            self.tabla.setItem(fila, 1, celda_texto(str(vehiculo.anio) if vehiculo.anio else "—"))
            self.tabla.setItem(fila, 2, celda_texto(vehiculo.placas))
            self.tabla.setItem(fila, 3, celda_texto(vehiculo.cliente.nombre))
            self.tabla.setItem(fila, 4, celda_texto(visita))
            self.tabla.setCellWidget(fila, 5, celda_botones(self._acciones(vehiculo, de_baja)))

    def _acciones(self, vehiculo, de_baja):
        acciones = [("Historial", "BotonEnlace", lambda _=False, v=vehiculo: self.historial(v))]
        if not de_baja:
            acciones += [
                ("Editar", "BotonEnlace", lambda _=False, v=vehiculo: self.editar(v)),
                ("Dar de baja", "BotonPeligro", lambda _=False, v=vehiculo: self.dar_de_baja(v)),
            ]
        elif not vehiculo.cliente.activo:
            acciones.append(("Reactiva primero al cliente", "", None))
        else:
            acciones.append(("Reactivar", "BotonEnlace", lambda _=False, v=vehiculo: self.reactivar(v)))
        return acciones

    # ---------- Acciones ----------

    def _recargar_con(self, aviso):
        if self.cargar():
            self.mensaje.mostrar("exito", aviso)

    def registrar(self):
        # Si hay filtro por cliente, el diálogo llega con ese cliente elegido
        dialogo = DialogoVehiculo(self.controladores, id_cliente=self.id_cliente, parent=self)
        if dialogo.exec() == QDialog.DialogCode.Accepted:
            self._recargar_con(dialogo.mensaje_exito)

    def editar(self, vehiculo):
        dialogo = DialogoVehiculo(self.controladores, vehiculo, parent=self)
        if dialogo.exec() == QDialog.DialogCode.Accepted:
            self._recargar_con(dialogo.mensaje_exito)

    def historial(self, vehiculo):
        DialogoHistorial(self.controladores, vehiculo.id_vehiculo, self).exec()
        # Desde el historial se pueden cambiar citas: la última visita puede cambiar
        self.cargar()

    def dar_de_baja(self, vehiculo):
        vehiculos = self.controladores.vehiculos
        if QMessageBox.question(self, "Dar de baja", vehiculos.confirmacion_baja(vehiculo)) != QMessageBox.StandardButton.Yes:
            return
        # 409: el vehículo tiene citas pendientes o en proceso
        resultado = ejecutar_con_espera(vehiculos.dar_de_baja, self.mensaje, vehiculo)
        if resultado.exito:
            self._recargar_con(resultado.mensaje)

    def reactivar(self, vehiculo):
        resultado = ejecutar_con_espera(self.controladores.vehiculos.reactivar, self.mensaje, vehiculo)
        if resultado.exito:
            self._recargar_con(resultado.mensaje)
