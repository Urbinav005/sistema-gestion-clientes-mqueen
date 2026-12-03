# Componentes que comparten las pantallas: tarjeta de número, etiquetas de stock y de cita,
# aviso de éxito o error, botones dentro de una celda y el cursor de espera mientras responde la API.
from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import (
    QAbstractItemView,
    QApplication,
    QDialog,
    QFrame,
    QGridLayout,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from modelos.acceso_datos import ErrorApi
from vistas.estilos import TONOS
from vistas.formato import TEXTO_ESTADO

# Letra del cuadrito de cada tarjeta, según su tono
SIMBOLO = {"azul": "P", "verde": "✓", "amarillo": "!", "rojo": "!"}
# RN-16: color de cada nivel de stock
TONO_ESTADO = {"suficiente": "verde", "bajo": "amarillo", "critico": "rojo"}
# RN-06: color de cada estado de cita
TONO_CITA = {"Pendiente": "amarillo", "En proceso": "azul", "Terminada": "verde", "Cancelada": "rojo"}


class CursorEspera:
    """Se usa con 'with': pone el cursor de espera y lo quita al terminar, aunque haya error."""

    def __enter__(self):
        QApplication.setOverrideCursor(Qt.CursorShape.WaitCursor)
        return self

    def __exit__(self, *args):
        QApplication.restoreOverrideCursor()
        return False


class TarjetaResumen(QFrame):
    """Tarjeta con un cuadrito de color, título, valor grande y subtítulo."""

    def __init__(self, titulo, subtitulo, tono, parent=None, simbolo=None):
        super().__init__(parent)
        self.setObjectName("Tarjeta")
        fondo, texto = TONOS[tono]

        # Si viene simbolo, reemplaza la letra de siempre
        icono = QLabel(simbolo or SIMBOLO.get(tono, "!"))
        icono.setFixedSize(32, 32)
        icono.setAlignment(Qt.AlignmentFlag.AlignCenter)
        icono.setStyleSheet(
            f"background: {fondo}; color: {texto}; border-radius: 8px; font-weight: 700;"
        )
        etiqueta_titulo = QLabel(titulo)
        etiqueta_titulo.setObjectName("TarjetaTitulo")

        encabezado = QHBoxLayout()
        encabezado.addWidget(icono)
        encabezado.addWidget(etiqueta_titulo, 1)

        self.valor = QLabel("—")
        self.valor.setObjectName("TarjetaValor")
        self.subtitulo = QLabel(subtitulo)
        self.subtitulo.setObjectName("TarjetaSubtitulo")

        diseno = QVBoxLayout(self)
        diseno.setContentsMargins(16, 14, 16, 14)
        diseno.addLayout(encabezado)
        diseno.addWidget(self.valor)
        diseno.addWidget(self.subtitulo)

    def actualizar(self, valor, subtitulo=None):
        self.valor.setText(str(valor))
        if subtitulo is not None:
            self.subtitulo.setText(subtitulo)


class EtiquetaStock(QLabel):
    """Etiqueta de color con el nivel de stock que manda la API (RN-16)."""

    def __init__(self, estado_stock, parent=None):
        super().__init__(TEXTO_ESTADO.get(estado_stock, estado_stock), parent)
        fondo, texto = TONOS[TONO_ESTADO.get(estado_stock, "azul")]
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setStyleSheet(
            f"background: {fondo}; color: {texto}; border-radius: 10px;"
            " padding: 3px 12px; font-size: 12px; font-weight: 600;"
        )


class EtiquetaCita(QLabel):
    """Etiqueta de color con el estado de una cita (RN-06)."""

    def __init__(self, estado, parent=None):
        super().__init__(parent)
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.cambiar(estado)

    def cambiar(self, estado):
        fondo, texto = TONOS[TONO_CITA.get(estado, "azul")]
        self.setText(estado)
        self.setStyleSheet(
            f"background: {fondo}; color: {texto}; border-radius: 10px;"
            " padding: 3px 12px; font-size: 12px; font-weight: 600;"
        )


def celda_botones(botones):
    """Recibe [(texto, objectName, función), …] y devuelve los botones listos para una celda de tabla."""
    contenedor = QWidget()
    diseno = QHBoxLayout(contenedor)
    diseno.setContentsMargins(4, 2, 4, 2)
    for texto, nombre, funcion in botones:
        if funcion is None:
            # Un texto gris sin botón (por ejemplo "Reactiva primero al cliente")
            etiqueta = QLabel(texto)
            etiqueta.setObjectName("Ayuda")
            diseno.addWidget(etiqueta)
            continue
        boton = QPushButton(texto)
        boton.setObjectName(nombre)
        boton.setCursor(Qt.CursorShape.PointingHandCursor)
        boton.clicked.connect(funcion)
        diseno.addWidget(boton)
    diseno.addStretch(1)
    return contenedor


def crear_tabla(columnas, estirar=0):
    """Tabla de solo lectura, selección por renglón y con la columna 'estirar' más ancha."""
    tabla = QTableWidget(0, len(columnas))
    tabla.setHorizontalHeaderLabels([c.upper() for c in columnas])
    tabla.verticalHeader().setVisible(False)
    tabla.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
    tabla.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
    tabla.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
    tabla.setShowGrid(False)
    tabla.verticalHeader().setDefaultSectionSize(42)
    cabecera = tabla.horizontalHeader()
    cabecera.setDefaultAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
    for columna in range(len(columnas)):
        modo = QHeaderView.ResizeMode.Stretch if columna == estirar else QHeaderView.ResizeMode.ResizeToContents
        cabecera.setSectionResizeMode(columna, modo)
    return tabla


def celda_texto(texto, negritas=False, ayuda=None):
    """Un QTableWidgetItem con texto, opcionalmente en negritas y con texto de ayuda."""
    celda = QTableWidgetItem(texto)
    if negritas:
        fuente = celda.font()
        fuente.setBold(True)
        celda.setFont(fuente)
    if ayuda:
        celda.setToolTip(ayuda)
    return celda


def titulo_pagina(titulo, subtitulo, boton=None):
    """Título, subtítulo y, a la derecha, un botón principal opcional."""
    etiqueta_titulo = QLabel(titulo)
    etiqueta_titulo.setObjectName("Titulo")
    etiqueta_subtitulo = QLabel(subtitulo)
    etiqueta_subtitulo.setObjectName("Subtitulo")
    textos = QVBoxLayout()
    textos.addWidget(etiqueta_titulo)
    textos.addWidget(etiqueta_subtitulo)
    diseno = QHBoxLayout()
    diseno.addLayout(textos, 1)
    if boton is not None:
        diseno.addWidget(boton, 0, Qt.AlignmentFlag.AlignTop)
    return diseno


def boton(texto, nombre, funcion):
    """Un QPushButton con su estilo (objectName) y la función que llama al dar clic."""
    nuevo = QPushButton(texto)
    nuevo.setObjectName(nombre)
    nuevo.setCursor(Qt.CursorShape.PointingHandCursor)
    nuevo.clicked.connect(funcion)
    return nuevo


def centrar(widget):
    """Pone un widget dentro de un contenedor para que no se estire en la celda."""
    contenedor = QWidget()
    diseno = QHBoxLayout(contenedor)
    diseno.setContentsMargins(6, 2, 6, 2)
    diseno.addWidget(widget)
    diseno.addStretch(1)
    return contenedor


class Mensaje(QLabel):
    """Aviso de éxito (verde) o de error (rojo). Con texto vacío se oculta."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.tipo = ""
        self.setWordWrap(True)
        self.hide()

    def mostrar(self, tipo, texto):
        self.tipo = tipo if texto else ""
        if not texto:
            self.clear()
            self.hide()
            return
        fondo, color = TONOS["verde" if tipo == "exito" else "rojo"]
        self.setStyleSheet(
            f"background: {fondo}; color: {color}; border-radius: 8px; padding: 10px 12px;"
        )
        self.setText(texto)
        self.show()


def llamar_api(funcion, mensaje, *argumentos):
    """Llama a la API con el cursor de espera. Devuelve (True, resultado) o (False, error).

    Si falla, el detalle se muestra en el Mensaje. Con un 401 no se muestra nada:
    la ventana principal regresa al login (RN-13).
    """
    try:
        with CursorEspera():
            return True, funcion(*argumentos)
    except ErrorApi as error:
        if error.estado != 401 and mensaje is not None:
            mensaje.mostrar("error", error.detalle)
        return False, error


# HERENCIA: DialogoBase hereda de QDialog; DialogoCita, DialogoCliente y DialogoVehiculo heredan de él
class DialogoBase(QDialog):
    """Ventana modal con título, subtítulo, un Mensaje y una rejilla de campos con su error debajo."""

    def __init__(self, cliente_api, titulo, subtitulo, parent=None, ancho=640):
        super().__init__(parent)
        self.cliente_api = cliente_api
        self.setModal(True)
        self.setWindowTitle(titulo)
        self.setMinimumWidth(ancho)
        self.errores = {}

        etiqueta_titulo = QLabel(titulo)
        etiqueta_titulo.setObjectName("Titulo")
        etiqueta_subtitulo = QLabel(subtitulo)
        etiqueta_subtitulo.setObjectName("Subtitulo")
        self.mensaje = Mensaje()

        self.rejilla = QGridLayout()
        self.rejilla.setHorizontalSpacing(20)
        self.rejilla.setVerticalSpacing(4)
        # Dos columnas del mismo ancho
        self.rejilla.setColumnStretch(0, 1)
        self.rejilla.setColumnStretch(1, 1)

        self.diseno = QVBoxLayout(self)
        self.diseno.setContentsMargins(28, 24, 28, 24)
        self.diseno.addWidget(etiqueta_titulo)
        self.diseno.addWidget(etiqueta_subtitulo)
        self.diseno.addSpacing(12)
        self.diseno.addWidget(self.mensaje)
        self.diseno.addLayout(self.rejilla)

    def agregar_campo(self, fila, columna, texto, control, campo, ayuda=None, columnas=1):
        """Etiqueta, control, error y ayuda, uno debajo del otro (ocupa 4 filas)."""
        etiqueta = QLabel(texto)
        etiqueta.setObjectName("Etiqueta")
        error = QLabel()
        error.setObjectName("ErrorCampo")
        error.setWordWrap(True)
        error.hide()
        self.errores[campo] = error
        self.rejilla.addWidget(etiqueta, fila, columna, 1, columnas)
        self.rejilla.addWidget(control, fila + 1, columna, 1, columnas)
        self.rejilla.addWidget(error, fila + 2, columna, 1, columnas)
        if ayuda:
            etiqueta_ayuda = QLabel(ayuda)
            etiqueta_ayuda.setObjectName("Ayuda")
            self.rejilla.addWidget(etiqueta_ayuda, fila + 3, columna, 1, columnas)

    def guardar(self):
        """Cada formulario hijo sobrescribe este método con su propio guardado."""
        raise NotImplementedError("Cada diálogo hijo debe sobrescribir guardar()")

    def agregar_botones(self, texto_guardar, nota=None):
        """Nota opcional al pie, "Cancelar" y el botón principal. Devuelve el botón principal."""
        if nota:
            etiqueta = QLabel(nota)
            etiqueta.setObjectName("Nota")
            self.diseno.addSpacing(8)
            self.diseno.addWidget(etiqueta)
        cancelar = boton("Cancelar", "BotonSecundario", self.reject)
        # POLIMORFISMO: el botón llama a self.guardar(), que cada hija sobrescribe
        guardar = boton(texto_guardar, "BotonPrincipal", self.guardar)
        guardar.setDefault(True)
        fila = QHBoxLayout()
        fila.addStretch(1)
        fila.addWidget(cancelar)
        fila.addWidget(guardar)
        self.diseno.addSpacing(12)
        self.diseno.addLayout(fila)
        return guardar

    def mostrar_errores(self, errores):
        for campo, etiqueta in self.errores.items():
            texto = errores.get(campo, "")
            etiqueta.setText(texto)
            etiqueta.setVisible(bool(texto))

    def llamar(self, funcion, *argumentos):
        """Como llamar_api, pero además pone cada error de la API bajo su campo.

        Con un 401 el diálogo se cierra solo; la ventana principal regresa al login (RN-13).
        """
        self.mensaje.mostrar("error", "")
        correcto, resultado = llamar_api(funcion, self.mensaje, *argumentos)
        if not correcto:
            if resultado.estado == 401:
                QTimer.singleShot(0, self.reject)
            else:
                self.mostrar_errores({e.get("campo"): e.get("mensaje", "") for e in resultado.errores})
        return correcto, resultado
