# Punto de entrada de la aplicación de escritorio: aplica los estilos y alterna entre
# la ventana de login y la principal. Se ejecuta con "python main.py" desde escritorio\.
import sys

from PySide6.QtWidgets import QApplication

from controladores.cliente_api import ClienteApi
from vistas.estilos import HOJA_DE_ESTILOS, fuente_de_la_aplicacion
from vistas.ventana_login import VentanaLogin
from vistas.ventana_principal import VentanaPrincipal


class Aplicacion:
    """Guarda el cliente de la API y la ventana que está abierta en cada momento."""

    def __init__(self):
        self.cliente_api = ClienteApi()
        self.ventana = None
        # La ventana que se acaba de cerrar se conserva hasta que Qt la borre
        self.ventana_anterior = None

    def _cambiar_a(self, nueva):
        anterior = self.ventana
        self.ventana = nueva
        nueva.show()
        if anterior is not None:
            anterior.hide()
            anterior.deleteLater()
        self.ventana_anterior = anterior

    def abrir_login(self, aviso=None):
        login = VentanaLogin(self.cliente_api, aviso)
        login.sesion_iniciada.connect(self.abrir_principal)
        self._cambiar_a(login)

    def abrir_principal(self):
        principal = VentanaPrincipal(self.cliente_api)
        principal.sesion_cerrada.connect(self.abrir_login)
        # RN-13: con la sesión vencida se regresa al login con el aviso
        principal.sesion_vencida.connect(lambda detalle: self.abrir_login(detalle))
        self._cambiar_a(principal)


def main():
    app = QApplication(sys.argv)
    app.setFont(fuente_de_la_aplicacion())
    app.setStyleSheet(HOJA_DE_ESTILOS)
    aplicacion = Aplicacion()
    aplicacion.abrir_login()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
