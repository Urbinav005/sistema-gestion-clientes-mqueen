# Ventana modal para dar de alta o editar una refacción. Revisa los datos antes de enviarlos
# y muestra bajo cada campo los errores que regresa la API.
from PySide6.QtWidgets import (
    QDialog,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPlainTextEdit,
    QPushButton,
    QVBoxLayout,
)

from controladores.cliente_api import ErrorApi
from controladores.validaciones import revisar_refaccion
from vistas.componentes import CursorEspera, Mensaje
from vistas.estilos import TONOS
from vistas.formato import calcular_estado_stock

LARGO_NOMBRE = 100
LARGO_DESCRIPCION = 255
CAMPOS = ("nombre", "descripcion", "cantidad", "stock_minimo", "precio_unitario")


def _entero_no_negativo(texto):
    """El número si el texto es un entero >= 0; si no, None."""
    limpio = texto.strip()
    return int(limpio) if limpio.isdecimal() else None


class DialogoRefaccion(QDialog):
    def __init__(self, cliente_api, pieza=None, parent=None):
        super().__init__(parent)
        self.cliente_api = cliente_api
        self.pieza = pieza
        self.pieza_guardada = None
        self.setModal(True)
        self.setWindowTitle("Editar refacción" if pieza else "Nueva refacción")
        self.setMinimumWidth(640)

        titulo = QLabel(self.windowTitle())
        titulo.setObjectName("Titulo")
        subtitulo = QLabel("Completa los datos de la refacción.")
        subtitulo.setObjectName("Subtitulo")
        self.mensaje = Mensaje()

        self.nombre = QLineEdit()
        self.nombre.setMaxLength(LARGO_NOMBRE)
        self.descripcion = QPlainTextEdit()
        self.descripcion.setFixedHeight(70)
        self.cantidad = QLineEdit()
        self.stock_minimo = QLineEdit()
        self.precio_unitario = QLineEdit()

        # Una etiqueta roja bajo cada campo para su error
        self.errores = {campo: self._etiqueta("", "ErrorCampo", oculta=True) for campo in CAMPOS}

        rejilla = QGridLayout()
        rejilla.setHorizontalSpacing(20)
        rejilla.setVerticalSpacing(4)
        self._agregar_campo(rejilla, 0, 0, "Nombre", self.nombre, "nombre", "Se guarda sin acentos.")
        self._agregar_campo(rejilla, 0, 1, "Precio unitario (MXN)", self.precio_unitario, "precio_unitario")
        self._agregar_campo(rejilla, 4, 0, "Cantidad en existencia", self.cantidad, "cantidad")
        self._agregar_campo(
            rejilla, 4, 1, "Stock mínimo", self.stock_minimo, "stock_minimo",
            "Al llegar a esta cantidad se marca como stock bajo.",
        )

        # RN-16: aviso de cómo quedará la pieza antes de guardar
        self.aviso_nivel = QLabel()
        self.aviso_nivel.hide()
        rejilla.addWidget(self.aviso_nivel, 8, 0, 1, 2)

        self._agregar_campo(rejilla, 9, 0, "Descripción", self.descripcion, "descripcion", "Opcional.", columnas=2)

        cancelar = QPushButton("Cancelar")
        cancelar.setObjectName("BotonSecundario")
        cancelar.clicked.connect(self.reject)
        self.guardar_boton = QPushButton("Guardar refacción")
        self.guardar_boton.setObjectName("BotonPrincipal")
        self.guardar_boton.setDefault(True)
        self.guardar_boton.clicked.connect(self.guardar)

        botones = QHBoxLayout()
        botones.addStretch(1)
        botones.addWidget(cancelar)
        botones.addWidget(self.guardar_boton)

        diseno = QVBoxLayout(self)
        diseno.setContentsMargins(28, 24, 28, 24)
        diseno.addWidget(titulo)
        diseno.addWidget(subtitulo)
        diseno.addSpacing(12)
        diseno.addWidget(self.mensaje)
        diseno.addLayout(rejilla)
        diseno.addSpacing(12)
        diseno.addLayout(botones)

        self.cantidad.textChanged.connect(self._actualizar_aviso)
        self.stock_minimo.textChanged.connect(self._actualizar_aviso)

        if pieza is not None:
            self.nombre.setText(pieza.nombre)
            self.descripcion.setPlainText(pieza.descripcion or "")
            self.cantidad.setText(str(pieza.cantidad))
            self.stock_minimo.setText(str(pieza.stock_minimo))
            # El texto tal como lo mandó la API ("95.50")
            self.precio_unitario.setText(str(pieza.precio_unitario))

    def _etiqueta(self, texto, nombre, oculta=False):
        etiqueta = QLabel(texto)
        etiqueta.setObjectName(nombre)
        if oculta:
            etiqueta.hide()
        return etiqueta

    def _agregar_campo(self, rejilla, fila, columna, texto, control, campo, ayuda=None, columnas=1):
        """Etiqueta, control, error y ayuda, uno debajo del otro."""
        rejilla.addWidget(self._etiqueta(texto, "Etiqueta"), fila, columna, 1, columnas)
        rejilla.addWidget(control, fila + 1, columna, 1, columnas)
        rejilla.addWidget(self.errores[campo], fila + 2, columna, 1, columnas)
        if ayuda:
            rejilla.addWidget(self._etiqueta(ayuda, "Ayuda"), fila + 3, columna, 1, columnas)

    def _actualizar_aviso(self):
        cantidad = _entero_no_negativo(self.cantidad.text())
        minimo = _entero_no_negativo(self.stock_minimo.text())
        nivel = None
        if cantidad is not None and minimo is not None:
            # RN-16: la misma fórmula del backend, solo para avisar
            nivel = calcular_estado_stock(cantidad, minimo)

        if nivel == "bajo":
            texto, tono = "Con estos datos la pieza quedará en Stock bajo.", "amarillo"
        elif nivel == "critico":
            texto, tono = "Con estos datos la pieza quedará en nivel Crítico.", "rojo"
        else:
            self.aviso_nivel.hide()
            return
        fondo, color = TONOS[tono]
        self.aviso_nivel.setStyleSheet(
            f"background: {fondo}; color: {color}; border-radius: 8px; padding: 8px 12px;"
        )
        self.aviso_nivel.setText(texto)
        self.aviso_nivel.show()

    def _mostrar_errores(self, errores):
        for campo, etiqueta in self.errores.items():
            texto = errores.get(campo, "")
            etiqueta.setText(texto)
            etiqueta.setVisible(bool(texto))

    def guardar(self):
        self.mensaje.mostrar("error", "")
        campos = {
            "nombre": self.nombre.text(),
            "cantidad": self.cantidad.text(),
            "stock_minimo": self.stock_minimo.text(),
            "precio_unitario": self.precio_unitario.text(),
        }
        errores = revisar_refaccion(campos)
        self._mostrar_errores(errores)
        if errores:
            return

        descripcion = self.descripcion.toPlainText().strip()[:LARGO_DESCRIPCION]
        datos = {
            "nombre": campos["nombre"],
            "descripcion": descripcion or None,
            "cantidad": int(campos["cantidad"].strip()),
            "stock_minimo": int(campos["stock_minimo"].strip()),
            # El dinero va como texto: nunca pasa por float
            "precio_unitario": campos["precio_unitario"].strip(),
        }

        self.guardar_boton.setEnabled(False)
        try:
            with CursorEspera():
                if self.pieza is None:
                    self.pieza_guardada = self.cliente_api.crear_pieza(datos)
                else:
                    self.pieza_guardada = self.cliente_api.actualizar_pieza(self.pieza.id_pieza, datos)
        except ErrorApi as error:
            if error.estado == 401:
                # RN-13: la sesión venció; la ventana principal regresa al login
                self.reject()
                return
            # Lo escrito no se pierde: solo se muestran los errores
            self.mensaje.mostrar("error", error.detalle)
            self._mostrar_errores({e.get("campo"): e.get("mensaje", "") for e in error.errores})
            return
        finally:
            self.guardar_boton.setEnabled(True)

        self.accept()
