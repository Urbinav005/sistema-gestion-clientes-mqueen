# Ventana modal para agendar o editar una cita (como el mockup 06). Al agendar se elige
# cliente y vehículo; la fecha se manda en hora local y sin zona, pegando textos.
from PySide6.QtCore import QDate, QTime
from PySide6.QtWidgets import (
    QComboBox,
    QDateEdit,
    QDialog,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPlainTextEdit,
    QTimeEdit,
    QWidget,
)

from controladores.validaciones import revisar_cita
from vistas.componentes import DialogoBase, boton
from vistas.dialogo_vehiculo import DialogoVehiculo
from vistas.formato import fecha_hora_para_api

LARGO_MOTIVO = 255
ESTADOS_CERRADOS = ("Terminada", "Cancelada")


# HERENCIA: DialogoCita hereda de DialogoBase
class DialogoCita(DialogoBase):
    def __init__(self, cliente_api, ticket=None, parent=None):
        self.ticket = ticket
        es_edicion = ticket is not None
        super().__init__(
            cliente_api,
            "Editar cita" if es_edicion else "Agendar nueva cita",
            "Registra la visita de un vehículo y el servicio solicitado.",
            parent,
        )
        self.cita_guardada = None

        # Cliente y vehículo: listas al agendar, texto fijo al editar
        if es_edicion:
            vehiculo = ticket.vehiculo
            self.cliente = QLabel(vehiculo.cliente.nombre)
            self.vehiculo = QLabel(f"{vehiculo.placas} · {vehiculo.marca} {vehiculo.modelo}")
            for etiqueta in (self.cliente, self.vehiculo):
                etiqueta.setObjectName("Etiqueta")
        else:
            # RN-12: cliente y vehículo se eligen de listas
            self.cliente = QComboBox()
            self.cliente.addItem("Selecciona un cliente", None)
            self.vehiculo = QComboBox()
            self.vehiculo.addItem("Selecciona un vehículo", None)
            self.vehiculo.setEnabled(False)
            self.cliente.currentIndexChanged.connect(self._cargar_vehiculos)

        # Si el cliente no tiene vehículos: aviso y botón para registrar uno
        self.sin_vehiculos = QWidget()
        aviso = QLabel("Este cliente no tiene vehículos registrados.")
        aviso.setObjectName("Ayuda")
        fila_aviso = QHBoxLayout(self.sin_vehiculos)
        fila_aviso.setContentsMargins(0, 0, 0, 0)
        fila_aviso.addWidget(aviso)
        fila_aviso.addWidget(boton("Registrar vehículo", "BotonEnlace", self._registrar_vehiculo))
        fila_aviso.addStretch(1)
        self.sin_vehiculos.hide()

        self.fecha = QDateEdit(QDate.currentDate())
        self.fecha.setCalendarPopup(True)
        self.fecha.setDisplayFormat("dd/MM/yyyy")
        self.hora = QTimeEdit(QTime(9, 0))
        self.hora.setDisplayFormat("HH:mm")
        self.motivo = QPlainTextEdit()
        self.motivo.setFixedHeight(70)
        self.costo = QLineEdit()

        self.agregar_campo(0, 0, "Cliente", self.cliente, "id_cliente")
        self.agregar_campo(0, 1, "Vehículo", self.vehiculo, "id_vehiculo")
        self.rejilla.addWidget(self.sin_vehiculos, 3, 1)
        self.agregar_campo(4, 0, "Fecha", self.fecha, "fecha")
        self.agregar_campo(4, 1, "Hora", self.hora, "hora")
        self.agregar_campo(
            8, 0, "Motivo de la visita", self.motivo, "motivo",
            "Ej. Cambio de aceite. Se guarda sin acentos.", columnas=2,
        )
        self.agregar_campo(12, 0, "Costo de mano de obra (MXN)", self.costo, "costo_mano_obra")

        nota = None if es_edicion else "La cita quedará registrada como Pendiente."
        self.guardar_boton = self.agregar_botones("Guardar cita", nota)

        if es_edicion:
            self._llenar(ticket)
        else:
            self._cargar_clientes()

    # ---------- Carga ----------

    def _cargar_clientes(self):
        correcto, clientes = self.llamar(self.cliente_api.listar_clientes)
        if correcto:
            for cliente in clientes:
                self.cliente.addItem(cliente.nombre, cliente.id_cliente)

    def _cargar_vehiculos(self, _indice=None):
        # Al cambiar de cliente, la lista de vehículos se vacía
        self.vehiculo.clear()
        self.vehiculo.addItem("Selecciona un vehículo", None)
        self.vehiculo.setEnabled(False)
        self.sin_vehiculos.hide()
        id_cliente = self.cliente.currentData()
        if id_cliente is None:
            return
        correcto, vehiculos = self.llamar(self.cliente_api.listar_vehiculos, None, id_cliente)
        if not correcto:
            return
        for vehiculo in vehiculos:
            self.vehiculo.addItem(f"{vehiculo.placas} · {vehiculo.marca} {vehiculo.modelo}", vehiculo.id_vehiculo)
        self.vehiculo.setEnabled(bool(vehiculos))
        self.sin_vehiculos.setVisible(not vehiculos)
        # Si solo tiene uno, queda elegido
        if len(vehiculos) == 1:
            self.vehiculo.setCurrentIndex(1)

    def _registrar_vehiculo(self):
        dialogo = DialogoVehiculo(self.cliente_api, id_cliente=self.cliente.currentData(), parent=self)
        if dialogo.exec() == QDialog.DialogCode.Accepted:
            self._cargar_vehiculos()

    def _llenar(self, ticket):
        # Fecha y hora salen del datetime tal cual (hora local, sin zona)
        self.fecha.setDate(QDate(ticket.fecha.year, ticket.fecha.month, ticket.fecha.day))
        self.hora.setTime(QTime(ticket.fecha.hour, ticket.fecha.minute))
        self.motivo.setPlainText(ticket.motivo)
        self.costo.setText("" if ticket.costo_mano_obra is None else str(ticket.costo_mano_obra))

        # RN-11: una cita Terminada o Cancelada ya no se modifica
        if ticket.estado in ESTADOS_CERRADOS:
            for control in (self.fecha, self.hora, self.motivo, self.costo):
                control.setEnabled(False)
            self.guardar_boton.hide()
            self.mensaje.mostrar("error", f"La cita está {ticket.estado} y ya no se puede modificar.")

    # ---------- Guardar ----------

    # POLIMORFISMO: sobrescribe guardar() de DialogoBase
    def guardar(self):
        es_edicion = self.ticket is not None
        campos = {
            "id_cliente": None if es_edicion else self.cliente.currentData(),
            "id_vehiculo": None if es_edicion else self.vehiculo.currentData(),
            "motivo": self.motivo.toPlainText(),
            "costo_mano_obra": self.costo.text(),
        }
        errores = revisar_cita(campos, es_edicion)
        self.mostrar_errores(errores)
        if errores:
            return

        costo = campos["costo_mano_obra"].strip()
        datos = {
            # Hora local sin zona, pegando textos: "2026-12-05" + "T" + "19:30" + ":00"
            "fecha": fecha_hora_para_api(
                self.fecha.date().toString("yyyy-MM-dd"), self.hora.time().toString("HH:mm")
            ),
            "motivo": campos["motivo"].strip()[:LARGO_MOTIVO],
            # El dinero va como texto; vacío cuenta como 0
            "costo_mano_obra": costo or "0",
        }

        self.guardar_boton.setEnabled(False)
        if es_edicion:
            correcto, cita = self.llamar(self.cliente_api.actualizar_cita, self.ticket.id_cita, datos)
        else:
            datos["id_vehiculo"] = int(campos["id_vehiculo"])
            correcto, cita = self.llamar(self.cliente_api.crear_cita, datos)
        self.guardar_boton.setEnabled(True)
        if correcto:
            self.cita_guardada = cita
            self.accept()
