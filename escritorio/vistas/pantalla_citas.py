# Agenda de citas (como el mockup 05): tira de la semana de lunes a domingo, filtro por
# estado y las citas del día elegido, ordenadas por hora. Abre el detalle y el alta de citas.
from datetime import date, timedelta

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QButtonGroup,
    QComboBox,
    QDialog,
    QFrame,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from vistas.componentes import (
    EtiquetaCita,
    Mensaje,
    boton,
    celda_botones,
    celda_texto,
    centrar,
    crear_tabla,
    llamar_api,
    titulo_pagina,
)
from vistas.dialogo_cita import DialogoCita
from vistas.dialogo_detalle_cita import DialogoDetalleCita
from vistas.formato import MESES, TEXTO_DIA, fecha_para_api, formato_hora, lunes_de

# RN-06: los únicos estados de una cita
FILTROS = [("Todos", None), ("Pendiente", "Pendiente"), ("En proceso", "En proceso"),
           ("Terminada", "Terminada"), ("Cancelada", "Cancelada")]


def texto_vehiculo(vehiculo):
    anio = f" {vehiculo.anio}" if vehiculo.anio else ""
    return f"{vehiculo.marca} {vehiculo.modelo}{anio}"


class PantallaCitas(QWidget):
    def __init__(self, cliente_api, parent=None):
        super().__init__(parent)
        self.cliente_api = cliente_api
        # "Hoy" se calcula al crear la pantalla
        self.hoy = date.today()
        self.dia = self.hoy
        self.citas = []

        agendar = boton("+ Agendar cita", "BotonPrincipal", self.agendar)

        # Tira de la semana
        self.mes = QLabel()
        self.mes.setObjectName("Seccion")
        navegacion = QHBoxLayout()
        navegacion.addWidget(self.mes)
        navegacion.addStretch(1)
        navegacion.addWidget(boton("‹ Semana anterior", "BotonSecundario", lambda: self.mover(-7)))
        navegacion.addWidget(boton("Hoy", "BotonSecundario", self.ir_a_hoy))
        navegacion.addWidget(boton("Semana siguiente ›", "BotonSecundario", lambda: self.mover(7)))

        self.grupo_dias = QButtonGroup(self)
        self.grupo_dias.setExclusive(True)
        dias = QHBoxLayout()
        dias.setSpacing(10)
        for indice in range(7):
            dia = QPushButton()
            dia.setObjectName("DiaSemana")
            dia.setCheckable(True)
            dia.setMinimumHeight(64)
            dia.setCursor(Qt.CursorShape.PointingHandCursor)
            self.grupo_dias.addButton(dia, indice)
            dias.addWidget(dia, 1)
        self.grupo_dias.idClicked.connect(self.elegir_dia)

        tarjeta_semana = QFrame()
        tarjeta_semana.setObjectName("Tarjeta")
        diseno_semana = QVBoxLayout(tarjeta_semana)
        diseno_semana.setContentsMargins(18, 14, 18, 14)
        diseno_semana.addLayout(navegacion)
        diseno_semana.addLayout(dias)

        # Filtro de estado: la lista se pide de inmediato
        self.filtro = QComboBox()
        for texto, valor in FILTROS:
            self.filtro.addItem(texto, valor)
        self.filtro.setMinimumWidth(180)
        self.filtro.currentIndexChanged.connect(self.cargar)
        filtros = QHBoxLayout()
        filtros.addWidget(self.filtro)
        filtros.addStretch(1)

        self.mensaje = Mensaje()

        titulo_tabla = QLabel("Citas programadas")
        titulo_tabla.setObjectName("TituloTarjeta")
        self.tabla = crear_tabla(["Hora", "Cliente", "Vehículo", "Servicio", "Estado", "Acciones"], estirar=3)
        self.tabla.cellDoubleClicked.connect(lambda fila, _c: self.ver(self.citas[fila]))
        self.vacio = QLabel("No hay citas para este día.")
        self.vacio.setObjectName("TextoGris")
        tarjeta_tabla = QFrame()
        tarjeta_tabla.setObjectName("Tarjeta")
        diseno_tabla = QVBoxLayout(tarjeta_tabla)
        diseno_tabla.setContentsMargins(18, 16, 18, 16)
        diseno_tabla.addWidget(titulo_tabla)
        diseno_tabla.addWidget(self.vacio)
        diseno_tabla.addWidget(self.tabla, 1)

        diseno = QVBoxLayout(self)
        diseno.setContentsMargins(28, 24, 28, 24)
        diseno.setSpacing(16)
        diseno.addLayout(titulo_pagina(
            "Agenda de citas", "Programa y consulta las visitas de los vehículos al taller.", agendar
        ))
        diseno.addWidget(tarjeta_semana)
        diseno.addLayout(filtros)
        diseno.addWidget(self.mensaje)
        diseno.addWidget(tarjeta_tabla, 1)

        self._pintar_semana()

    # ---------- Semana ----------

    def _pintar_semana(self):
        self.mes.setText(f"{MESES[self.dia.month - 1]} {self.dia.year}")
        lunes = lunes_de(self.dia)
        for indice in range(7):
            dia = lunes + timedelta(days=indice)
            texto = f"{TEXTO_DIA[indice]}\n{dia.day}"
            if dia == self.hoy:
                texto += "   Hoy"
            boton_dia = self.grupo_dias.button(indice)
            boton_dia.setText(texto)
            boton_dia.setChecked(dia == self.dia)

    def elegir_dia(self, indice):
        self.dia = lunes_de(self.dia) + timedelta(days=indice)
        self._pintar_semana()
        self.cargar()

    def mover(self, dias):
        self.dia = self.dia + timedelta(days=dias)
        self._pintar_semana()
        self.cargar()

    def ir_a_hoy(self):
        self.dia = self.hoy
        self._pintar_semana()
        self.cargar()

    # ---------- Carga ----------

    def showEvent(self, evento):
        # Cada vez que se muestra la pantalla (no al restaurar la ventana minimizada)
        super().showEvent(evento)
        if not evento.spontaneous():
            self.cargar()

    def cargar(self):
        correcto, citas = llamar_api(
            self.cliente_api.listar_citas, self.mensaje, fecha_para_api(self.dia), self.filtro.currentData()
        )
        if not correcto:
            return False
        if self.mensaje.tipo == "error":
            self.mensaje.mostrar("error", "")
        # El backend las manda de la más reciente a la más antigua; aquí van por hora
        self.citas = sorted(citas, key=lambda cita: cita.fecha)
        self._llenar_tabla()
        return True

    def _llenar_tabla(self):
        self.vacio.setVisible(not self.citas)
        self.tabla.setVisible(bool(self.citas))
        self.tabla.setRowCount(len(self.citas))
        for fila, cita in enumerate(self.citas):
            self.tabla.setItem(fila, 0, celda_texto(formato_hora(cita.fecha), negritas=True))
            self.tabla.setItem(fila, 1, celda_texto(cita.vehiculo.cliente.nombre))
            self.tabla.setItem(fila, 2, celda_texto(texto_vehiculo(cita.vehiculo)))
            self.tabla.setItem(fila, 3, celda_texto(cita.motivo, ayuda=cita.motivo))
            self.tabla.setCellWidget(fila, 4, centrar(EtiquetaCita(cita.estado)))
            self.tabla.setCellWidget(
                fila, 5, celda_botones([("Ver", "BotonEnlace", lambda _=False, c=cita: self.ver(c))])
            )

    # ---------- Acciones ----------

    def ver(self, cita):
        if abrir_detalle(self.cliente_api, cita.id_cita, self):
            self.cargar()

    def agendar(self):
        dialogo = DialogoCita(self.cliente_api, parent=self)
        if dialogo.exec() != QDialog.DialogCode.Accepted:
            return
        self.cargar()
        # Se abre el detalle de la cita nueva para agregarle refacciones
        if abrir_detalle(self.cliente_api, dialogo.cita_guardada.id_cita, self, aviso="Cita guardada"):
            self.cargar()


def abrir_detalle(cliente_api, id_cita, parent, aviso=None):
    """Abre el detalle de una cita y devuelve True si hubo cambios."""
    dialogo = DialogoDetalleCita(cliente_api, id_cita, parent, aviso)
    dialogo.exec()
    return dialogo.hubo_cambios
