# Componentes que comparten las pantallas: tarjeta de número, etiqueta de stock, aviso
# de éxito o error, y el cursor de espera mientras responde la API.
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication, QFrame, QHBoxLayout, QLabel, QVBoxLayout

from vistas.estilos import TONOS
from vistas.formato import TEXTO_ESTADO

# Letra del cuadrito de cada tarjeta, según su tono
SIMBOLO = {"azul": "P", "verde": "✓", "amarillo": "!", "rojo": "!"}
# RN-16: color de cada nivel de stock
TONO_ESTADO = {"suficiente": "verde", "bajo": "amarillo", "critico": "rojo"}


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

    def __init__(self, titulo, subtitulo, tono, parent=None):
        super().__init__(parent)
        self.setObjectName("Tarjeta")
        fondo, texto = TONOS[tono]

        icono = QLabel(SIMBOLO[tono])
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
