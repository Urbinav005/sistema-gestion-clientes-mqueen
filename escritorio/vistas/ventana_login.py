# Ventana de acceso del administrador (como el mockup 01): usuario y contraseña.
# Si la API acepta, emite la señal sesion_iniciada.
from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QApplication,
    QFrame,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from controladores.cliente_api import ErrorApi
from vistas.componentes import CursorEspera, Mensaje


def crear_marca(tamano_logo=40):
    """Logo "AG" con el nombre del taller; lo usan el login y la barra lateral."""
    logo = QLabel("AG")
    logo.setObjectName("Logo")
    logo.setFixedSize(tamano_logo, tamano_logo)
    logo.setAlignment(Qt.AlignmentFlag.AlignCenter)

    nombre = QLabel("TALLER AUTO GREEN")
    nombre.setObjectName("MarcaNombre")
    sub = QLabel("SISTEMA ADMINISTRATIVO")
    sub.setObjectName("MarcaSub")

    textos = QVBoxLayout()
    textos.setSpacing(0)
    textos.addWidget(nombre)
    textos.addWidget(sub)

    marca = QHBoxLayout()
    marca.setSpacing(12)
    marca.addWidget(logo)
    marca.addLayout(textos)
    marca.addStretch(1)
    return marca


class VentanaLogin(QWidget):
    sesion_iniciada = Signal()

    def __init__(self, cliente_api, aviso=None, parent=None):
        super().__init__(parent)
        self.cliente_api = cliente_api
        self.setWindowTitle("Taller Auto Green · Iniciar sesión")
        self.resize(900, 560)
        self.setMinimumSize(800, 520)
        self.setObjectName("Fondo")

        diseno = QHBoxLayout(self)
        diseno.setContentsMargins(0, 0, 0, 0)
        diseno.setSpacing(0)
        diseno.addWidget(self._crear_panel(), 1)
        diseno.addWidget(self._crear_formulario(), 1)

        # Sesión vencida: el aviso se muestra al abrir
        if aviso:
            self.mensaje.mostrar("error", aviso)

    def _crear_panel(self):
        panel = QFrame()
        panel.setObjectName("PanelLogin")

        lema = QLabel("Control total de tu taller.")
        lema.setWordWrap(True)
        lema.setStyleSheet("font-size: 30px; font-weight: 700;")
        texto = QLabel("Clientes, citas, vehículos e inventario en un solo sistema.")
        texto.setWordWrap(True)
        texto.setStyleSheet("font-size: 15px; color: #D5DBE4;")

        diseno = QVBoxLayout(panel)
        diseno.setContentsMargins(48, 44, 48, 44)
        diseno.addLayout(crear_marca(48))
        diseno.addStretch(1)
        diseno.addWidget(lema)
        diseno.addSpacing(12)
        diseno.addWidget(texto)
        diseno.addStretch(2)
        return panel

    def _crear_formulario(self):
        contenedor = QFrame()
        contenedor.setObjectName("FormularioLogin")
        contenedor.setStyleSheet("#FormularioLogin { background: #FFFFFF; }")

        titulo = QLabel("Bienvenido de nuevo")
        titulo.setObjectName("Titulo")
        subtitulo = QLabel("Ingresa con tu cuenta de administrador.")
        subtitulo.setObjectName("Subtitulo")

        self.mensaje = Mensaje()

        self.usuario = QLineEdit()
        self.usuario.setPlaceholderText("admin")
        self.error_usuario = self._etiqueta_error()

        self.password = QLineEdit()
        self.password.setEchoMode(QLineEdit.EchoMode.Password)
        self.error_password = self._etiqueta_error()

        ayuda = QLabel("Acceso exclusivo para personal administrativo.")
        ayuda.setObjectName("Ayuda")

        self.boton = QPushButton("Entrar al sistema")
        self.boton.setObjectName("BotonPrincipal")
        self.boton.setCursor(Qt.CursorShape.PointingHandCursor)
        self.boton.clicked.connect(self.entrar)
        # Enter en cualquiera de los dos campos equivale a dar clic en el botón
        self.usuario.returnPressed.connect(self.entrar)
        self.password.returnPressed.connect(self.entrar)

        olvido = QLabel("¿Olvidaste tu contraseña? Contacta al responsable.")
        olvido.setObjectName("Ayuda")

        etiqueta_usuario = QLabel("Usuario")
        etiqueta_usuario.setObjectName("Etiqueta")
        etiqueta_password = QLabel("Contraseña")
        etiqueta_password.setObjectName("Etiqueta")

        formulario = QVBoxLayout()
        formulario.setSpacing(6)
        formulario.addWidget(titulo)
        formulario.addWidget(subtitulo)
        formulario.addSpacing(18)
        formulario.addWidget(self.mensaje)
        formulario.addWidget(etiqueta_usuario)
        formulario.addWidget(self.usuario)
        formulario.addWidget(self.error_usuario)
        formulario.addSpacing(6)
        formulario.addWidget(etiqueta_password)
        formulario.addWidget(self.password)
        formulario.addWidget(self.error_password)
        formulario.addWidget(ayuda)
        formulario.addSpacing(16)
        formulario.addWidget(self.boton)
        formulario.addSpacing(16)
        formulario.addWidget(olvido)

        diseno = QVBoxLayout(contenedor)
        diseno.setContentsMargins(56, 40, 56, 40)
        diseno.addStretch(1)
        diseno.addLayout(formulario)
        diseno.addStretch(1)
        return contenedor

    def _etiqueta_error(self):
        etiqueta = QLabel()
        etiqueta.setObjectName("ErrorCampo")
        etiqueta.hide()
        return etiqueta

    def _mostrar_error(self, etiqueta, texto):
        etiqueta.setText(texto)
        etiqueta.setVisible(bool(texto))

    def entrar(self):
        self.mensaje.mostrar("error", "")
        usuario = self.usuario.text()
        password = self.password.text()

        # Revisión rápida: no se llama a la API con campos vacíos
        self._mostrar_error(self.error_usuario, "El usuario es obligatorio" if not usuario.strip() else "")
        self._mostrar_error(self.error_password, "La contraseña es obligatoria" if not password else "")
        if not usuario.strip() or not password:
            return

        self.boton.setEnabled(False)
        self.boton.setText("Entrando…")
        QApplication.processEvents()
        try:
            with CursorEspera():
                self.cliente_api.iniciar_sesion(usuario, password)
        except ErrorApi as error:
            if error.estado == 401:
                self.mensaje.mostrar("error", error.detalle)
                self.password.clear()
                self.password.setFocus()
            elif error.errores:
                # 400 o 422: cada error bajo su campo
                por_campo = {e.get("campo"): e.get("mensaje", "") for e in error.errores}
                self._mostrar_error(self.error_usuario, por_campo.get("usuario", ""))
                self._mostrar_error(self.error_password, por_campo.get("password", ""))
                if "usuario" not in por_campo and "password" not in por_campo:
                    self.mensaje.mostrar("error", error.detalle)
            else:
                self.mensaje.mostrar("error", error.detalle)
            return
        finally:
            self.boton.setEnabled(True)
            self.boton.setText("Entrar al sistema")

        self.sesion_iniciada.emit()
