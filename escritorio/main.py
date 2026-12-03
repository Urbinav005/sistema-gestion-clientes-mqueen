# Punto de entrada de la aplicación de escritorio: crea el Modelo (acceso a datos) y los controladores,
# aplica los estilos y alterna entre la ventana de login y la principal. Se ejecuta con "python main.py".
import sys
import traceback

from PySide6.QtWidgets import QApplication, QMessageBox

from controladores.controladores import Controladores
from modelos.acceso_datos import ClienteApi
from vistas.estilos import HOJA_DE_ESTILOS, fuente_de_la_aplicacion
from vistas.ventana_login import VentanaLogin
from vistas.ventana_principal import VentanaPrincipal


class Aplicacion:
    """Guarda los controladores y la ventana que está abierta en cada momento."""

    def __init__(self):
        # MVC: el Modelo (ClienteApi) solo lo usan los controladores; las ventanas reciben los controladores
        self.controladores = Controladores(ClienteApi())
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
        login = VentanaLogin(self.controladores, aviso)
        login.sesion_iniciada.connect(self.abrir_principal)
        self._cambiar_a(login)

    def abrir_principal(self):
        principal = VentanaPrincipal(self.controladores)
        principal.sesion_cerrada.connect(self.abrir_login)
        # RN-13: con la sesión vencida se regresa al login con el aviso
        principal.sesion_vencida.connect(lambda detalle: self.abrir_login(detalle))
        self._cambiar_a(principal)


def red_de_seguridad(tipo, valor, rastro):
    """Si algo no previsto falla en un clic, se avisa y la aplicación sigue abierta."""
    traceback.print_exception(tipo, valor, rastro)
    QMessageBox.critical(None, "Error", "Ocurrió un error inesperado. La aplicación sigue abierta.")


def main():
    app = QApplication(sys.argv)
    # Red de seguridad: ningún error no previsto cierra la aplicación
    sys.excepthook = red_de_seguridad
    app.setFont(fuente_de_la_aplicacion())
    app.setStyleSheet(HOJA_DE_ESTILOS)
    aplicacion = Aplicacion()
    aplicacion.abrir_login()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
