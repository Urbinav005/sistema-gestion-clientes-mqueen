# Aviso para las secciones del menú que todavía no tienen pantalla en el escritorio.
from PySide6.QtWidgets import QLabel, QVBoxLayout, QWidget


class PantallaProximamente(QWidget):
    def __init__(self, titulo, parent=None):
        super().__init__(parent)
        etiqueta_titulo = QLabel(titulo)
        etiqueta_titulo.setObjectName("Titulo")
        texto = QLabel("Esta sección estará disponible próximamente.")
        texto.setObjectName("Subtitulo")

        diseno = QVBoxLayout(self)
        diseno.setContentsMargins(28, 28, 28, 28)
        diseno.addWidget(etiqueta_titulo)
        diseno.addWidget(texto)
        diseno.addStretch(1)
