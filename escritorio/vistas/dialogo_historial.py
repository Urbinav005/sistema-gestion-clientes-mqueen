# Historial de citas de un vehículo (RF-12): fecha, hora, motivo, estado y total de cada cita,
# con "Ver" para abrir su detalle.
from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QDialog, QHBoxLayout, QLabel, QVBoxLayout

from vistas.componentes import (
    EtiquetaCita,
    Mensaje,
    boton,
    celda_botones,
    celda_texto,
    centrar,
    crear_tabla,
    ejecutar_con_espera,
)
from vistas.formato import formato_dinero, formato_fecha, formato_hora
from vistas.pantalla_citas import abrir_detalle


class DialogoHistorial(QDialog):
    def __init__(self, controladores, id_vehiculo, parent=None):
        super().__init__(parent)
        self.controladores = controladores
        self.id_vehiculo = id_vehiculo
        self.citas = []
        self.setModal(True)
        self.setWindowTitle("Historial del vehículo")
        self.resize(820, 520)

        self.titulo = QLabel("Historial")
        self.titulo.setObjectName("Titulo")
        self.subtitulo = QLabel()
        self.subtitulo.setObjectName("Subtitulo")
        self.mensaje = Mensaje()
        self.tabla = crear_tabla(["Fecha", "Hora", "Motivo", "Estado", "Total", "Acciones"], estirar=2)
        self.tabla.cellDoubleClicked.connect(lambda fila, _c: self.ver(self.citas[fila]))
        self.vacio = QLabel("Este vehículo todavía no tiene citas.")
        self.vacio.setObjectName("TextoGris")
        self.vacio.hide()

        botones = QHBoxLayout()
        botones.addStretch(1)
        botones.addWidget(boton("Cerrar", "BotonSecundario", self.accept))

        diseno = QVBoxLayout(self)
        diseno.setContentsMargins(24, 20, 24, 20)
        diseno.addWidget(self.titulo)
        diseno.addWidget(self.subtitulo)
        diseno.addSpacing(8)
        diseno.addWidget(self.mensaje)
        diseno.addWidget(self.vacio)
        diseno.addWidget(self.tabla, 1)
        diseno.addLayout(botones)

        self.cargar()

    def _llamar(self, funcion, *argumentos):
        """Llama al controlador. Devuelve (True, dato) o (False, Resultado con el error)."""
        resultado = ejecutar_con_espera(funcion, self.mensaje, *argumentos)
        if resultado.sesion_vencida:
            # RN-13: el diálogo se cierra y la ventana principal regresa al login
            QTimer.singleShot(0, self.reject)
        if resultado.exito:
            return True, resultado.dato
        return False, resultado

    def cargar(self):
        correcto, vehiculo = self._llamar(self.controladores.vehiculos.obtener, self.id_vehiculo)
        if not correcto:
            self.tabla.hide()
            return
        self.titulo.setText(f"Historial de {vehiculo.marca} {vehiculo.modelo}")
        self.subtitulo.setText(f"{vehiculo.placas} · {vehiculo.cliente.nombre}")

        # RF-12: todas las citas del vehículo, la más reciente primero
        correcto, citas = self._llamar(self.controladores.vehiculos.historial, self.id_vehiculo)
        if not correcto:
            return
        self.citas = citas
        self.vacio.setVisible(not citas)
        self.tabla.setVisible(bool(citas))
        self.tabla.setRowCount(len(citas))
        for fila, cita in enumerate(citas):
            self.tabla.setItem(fila, 0, celda_texto(formato_fecha(cita.fecha)))
            self.tabla.setItem(fila, 1, celda_texto(formato_hora(cita.fecha)))
            self.tabla.setItem(fila, 2, celda_texto(cita.motivo, ayuda=cita.motivo))
            self.tabla.setCellWidget(fila, 3, centrar(EtiquetaCita(cita.estado)))
            # RN-09: el total lo calcula el backend
            self.tabla.setItem(fila, 4, celda_texto(formato_dinero(cita.total)))
            self.tabla.setCellWidget(
                fila, 5, celda_botones([("Ver", "BotonEnlace", lambda _=False, c=cita: self.ver(c))])
            )

    def ver(self, cita):
        if abrir_detalle(self.controladores, cita.id_cita, self):
            self.cargar()
