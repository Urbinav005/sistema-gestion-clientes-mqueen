# Ventana principal: barra lateral con el menú, barra superior con el administrador y
# "Cerrar sesión", y las pantallas en un QStackedWidget.
from PySide6.QtCore import Qt, QTimer, Signal
from PySide6.QtWidgets import (
    QApplication,
    QButtonGroup,
    QFrame,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QPushButton,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)

from vistas.pantalla_citas import PantallaCitas
from vistas.pantalla_clientes import PantallaClientes
from vistas.pantalla_inventario import PantallaInventario
from vistas.pantalla_resumen import PantallaResumen
from vistas.pantalla_vehiculos import PantallaVehiculos
from vistas.ventana_login import crear_marca

# Mismo orden que el menú de la web. Los íconos son caracteres simples.
OPCIONES = [
    ("Resumen", "⌂"),
    ("Clientes", "◎"),
    ("Citas", "◷"),
    ("Vehículos", "◇"),
    ("Inventario", "▦"),
]
INDICE_RESUMEN = 0
INDICE_CLIENTES = 1
INDICE_CITAS = 2
INDICE_VEHICULOS = 3
INDICE_INVENTARIO = 4
# Nombres que usan las pantallas en la señal ir_a
INDICES = {"resumen": INDICE_RESUMEN, "clientes": INDICE_CLIENTES, "citas": INDICE_CITAS,
           "vehiculos": INDICE_VEHICULOS, "inventario": INDICE_INVENTARIO}
# Máximo de diálogos que se cierran al vencer la sesión (para no quedarse en un ciclo)
MAXIMO_DIALOGOS = 10


def iniciales(nombre):
    # "Rodolfo Urbina" → "RU"; "Administrador" → "AD"
    palabras = nombre.split()
    if not palabras:
        return "?"
    if len(palabras) == 1:
        return palabras[0][:2].upper()
    return (palabras[0][0] + palabras[1][0]).upper()


class VentanaPrincipal(QMainWindow):
    sesion_cerrada = Signal()
    sesion_vencida = Signal(str)

    def __init__(self, cliente_api, parent=None):
        super().__init__(parent)
        self.cliente_api = cliente_api
        self.setWindowTitle("Taller Auto Green · Sistema administrativo")
        self.setMinimumSize(1100, 700)
        # RN-13: cualquier 401 regresa al login (una sola vez)
        self.cliente_api.al_vencer_sesion = self._al_vencer_sesion
        self._sesion_vencida = False

        nombre = cliente_api.administrador.nombre if cliente_api.administrador else "Administrador"

        # Una pantalla por opción del menú, en el mismo orden
        self.pantalla_resumen = PantallaResumen(cliente_api)
        self.pantalla_clientes = PantallaClientes(cliente_api)
        self.pantalla_citas = PantallaCitas(cliente_api)
        self.pantalla_vehiculos = PantallaVehiculos(cliente_api)
        self.pantalla_inventario = PantallaInventario(cliente_api)
        self.pantallas = QStackedWidget()
        for pantalla in (
            self.pantalla_resumen,
            self.pantalla_clientes,
            self.pantalla_citas,
            self.pantalla_vehiculos,
            self.pantalla_inventario,
        ):
            self.pantallas.addWidget(pantalla)

        # Navegación entre pantallas: del Resumen a otra pantalla, y de un cliente a sus vehículos
        self.pantalla_resumen.ir_a.connect(lambda nombre: self.ir_a(INDICES[nombre]))
        self.pantalla_clientes.ver_vehiculos_de.connect(self._ver_vehiculos_de)

        derecha = QWidget()
        diseno_derecha = QVBoxLayout(derecha)
        diseno_derecha.setContentsMargins(0, 0, 0, 0)
        diseno_derecha.setSpacing(0)
        diseno_derecha.addWidget(self._crear_barra_superior(nombre))
        diseno_derecha.addWidget(self.pantallas, 1)

        central = QWidget()
        central.setObjectName("Fondo")
        diseno = QHBoxLayout(central)
        diseno.setContentsMargins(0, 0, 0, 0)
        diseno.setSpacing(0)
        diseno.addWidget(self._crear_barra_lateral(nombre))
        diseno.addWidget(derecha, 1)
        self.setCentralWidget(central)

        # Al abrir, la pantalla de inicio es el Resumen
        self.grupo.button(INDICE_RESUMEN).setChecked(True)
        self._mostrar(INDICE_RESUMEN)

    def _crear_barra_lateral(self, nombre):
        barra = QFrame()
        barra.setObjectName("BarraLateral")
        barra.setFixedWidth(230)

        titulo_menu = QLabel("MENÚ PRINCIPAL")
        titulo_menu.setObjectName("MenuTitulo")

        # Botones marcables: solo uno a la vez
        self.grupo = QButtonGroup(self)
        self.grupo.setExclusive(True)
        menu = QVBoxLayout()
        menu.setSpacing(4)
        menu.addWidget(titulo_menu)
        menu.addSpacing(6)
        for indice, (texto, icono) in enumerate(OPCIONES):
            boton = QPushButton(f"{icono}   {texto}")
            boton.setObjectName("MenuOpcion")
            boton.setCheckable(True)
            boton.setCursor(Qt.CursorShape.PointingHandCursor)
            self.grupo.addButton(boton, indice)
            menu.addWidget(boton)
        self.grupo.idClicked.connect(self._mostrar)

        circulo = QLabel(iniciales(nombre))
        circulo.setObjectName("AdminIniciales")
        circulo.setFixedSize(36, 36)
        circulo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        nombre_admin = QLabel(nombre)
        nombre_admin.setObjectName("AdminNombre")
        acceso = QLabel("Acceso interno")
        acceso.setObjectName("AdminSub")
        textos_admin = QVBoxLayout()
        textos_admin.setSpacing(0)
        textos_admin.addWidget(nombre_admin)
        textos_admin.addWidget(acceso)
        admin = QHBoxLayout()
        admin.addWidget(circulo)
        admin.addLayout(textos_admin, 1)

        diseno = QVBoxLayout(barra)
        diseno.setContentsMargins(16, 20, 16, 20)
        diseno.addLayout(crear_marca())
        diseno.addSpacing(16)
        diseno.addWidget(self._separador())
        diseno.addSpacing(20)
        diseno.addLayout(menu)
        diseno.addStretch(1)
        diseno.addWidget(self._separador())
        diseno.addSpacing(16)
        diseno.addLayout(admin)
        return barra

    def _separador(self):
        linea = QFrame()
        linea.setObjectName("Separador")
        return linea

    def _crear_barra_superior(self, nombre):
        barra = QFrame()
        barra.setObjectName("BarraSuperior")
        barra.setFixedHeight(64)

        self.ubicacion = QLabel()
        self.ubicacion.setObjectName("Ubicacion")
        nombre_admin = QLabel(nombre)
        nombre_admin.setObjectName("NombreAdmin")
        salir = QPushButton("Cerrar sesión")
        salir.setObjectName("BotonSecundario")
        salir.setCursor(Qt.CursorShape.PointingHandCursor)
        salir.clicked.connect(self.cerrar_sesion)

        diseno = QHBoxLayout(barra)
        diseno.setContentsMargins(28, 0, 28, 0)
        diseno.addWidget(self.ubicacion)
        diseno.addStretch(1)
        diseno.addWidget(nombre_admin)
        diseno.addSpacing(12)
        diseno.addWidget(salir)
        return barra

    def _mostrar(self, indice):
        self.pantallas.setCurrentIndex(indice)
        self.ubicacion.setText(OPCIONES[indice][0])

    def ir_a(self, indice):
        """Cambia de pantalla como si se hubiera dado clic en el menú."""
        self.grupo.button(indice).setChecked(True)
        self._mostrar(indice)

    def _ver_vehiculos_de(self, id_cliente, nombre):
        self.pantalla_vehiculos.filtrar_por_cliente(id_cliente, nombre)
        self.ir_a(INDICE_VEHICULOS)

    def cerrar_sesion(self):
        self.cliente_api.cerrar_sesion()
        self.sesion_cerrada.emit()

    def _al_vencer_sesion(self, detalle):
        # Solo la primera vez: las llamadas que sigan también responden 401
        if self._sesion_vencida:
            return
        self._sesion_vencida = True
        # Se cierran todos los diálogos abiertos, del de arriba al de abajo
        for _vuelta in range(MAXIMO_DIALOGOS):
            modal = QApplication.activeModalWidget()
            if modal is None or modal is self or not hasattr(modal, "reject"):
                break
            modal.reject()
        # Se avisa cuando termine lo que se está haciendo (después de manejar el error)
        QTimer.singleShot(0, lambda: self.sesion_vencida.emit(detalle))
