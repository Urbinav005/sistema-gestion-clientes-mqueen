# Pantalla de control de inventario (equivale al mockup 08): tarjetas de resumen, buscador,
# filtro por nivel de stock y tabla de refacciones con editar y eliminar.
from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import (
    QAbstractItemView,
    QComboBox,
    QFrame,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from controladores.cliente_api import ErrorApi
from vistas.componentes import CursorEspera, EtiquetaStock, Mensaje, TarjetaResumen
from vistas.dialogo_refaccion import DialogoRefaccion
from vistas.formato import formato_dinero

# Espera desde la última tecla antes de buscar
ESPERA_BUSQUEDA = 300
COLUMNAS = ["Producto", "Existencia", "Mínimo", "Precio", "Estado", "Acciones"]
FILTROS = [("Todos", ""), ("Suficiente", "suficiente"), ("Stock bajo", "bajo"), ("Crítico", "critico")]


def texto_piezas(numero):
    return f"{numero} {'pieza' if numero == 1 else 'piezas'}"


def centrar(widget):
    """Pone un widget dentro de un contenedor para que no se estire en la celda."""
    contenedor = QWidget()
    diseno = QHBoxLayout(contenedor)
    diseno.setContentsMargins(6, 2, 6, 2)
    diseno.addWidget(widget)
    diseno.addStretch(1)
    return contenedor


class PantallaInventario(QWidget):
    def __init__(self, cliente_api, parent=None):
        super().__init__(parent)
        self.cliente_api = cliente_api
        self.piezas = []

        # Encabezado
        titulo = QLabel("Control de inventario")
        titulo.setObjectName("Titulo")
        subtitulo = QLabel("Administra refacciones y revisa las existencias disponibles.")
        subtitulo.setObjectName("Subtitulo")
        textos = QVBoxLayout()
        textos.addWidget(titulo)
        textos.addWidget(subtitulo)
        nueva = QPushButton("+ Nueva refacción")
        nueva.setObjectName("BotonPrincipal")
        nueva.setCursor(Qt.CursorShape.PointingHandCursor)
        nueva.clicked.connect(self.nueva)
        encabezado = QHBoxLayout()
        encabezado.addLayout(textos, 1)
        encabezado.addWidget(nueva, 0, Qt.AlignmentFlag.AlignTop)

        # RN-16: las tarjetas usan los mismos niveles que la tabla
        self.tarjeta_total = TarjetaResumen("Productos registrados", "", "azul")
        self.tarjeta_suficiente = TarjetaResumen("Stock suficiente", "Arriba del mínimo", "verde")
        self.tarjeta_bajo = TarjetaResumen("Stock bajo", "Próximos a agotarse", "amarillo")
        self.tarjeta_critico = TarjetaResumen("Stock crítico", "Necesitan reposición", "rojo")
        tarjetas = QHBoxLayout()
        tarjetas.setSpacing(16)
        for tarjeta in (self.tarjeta_total, self.tarjeta_suficiente, self.tarjeta_bajo, self.tarjeta_critico):
            tarjetas.addWidget(tarjeta, 1)

        # Buscador y filtro
        self.buscador = QLineEdit()
        self.buscador.setPlaceholderText("Buscar por nombre o descripción")
        self.buscador.setClearButtonEnabled(True)
        self.buscador.setMaximumWidth(420)
        self.filtro = QComboBox()
        for texto, valor in FILTROS:
            self.filtro.addItem(texto, valor)
        self.filtro.setMinimumWidth(160)
        filtros = QHBoxLayout()
        filtros.addWidget(self.buscador, 1)
        filtros.addWidget(self.filtro)
        filtros.addStretch(1)

        # La búsqueda espera 300 ms desde la última tecla; el filtro pide la lista de inmediato
        self.temporizador = QTimer(self)
        self.temporizador.setSingleShot(True)
        self.temporizador.setInterval(ESPERA_BUSQUEDA)
        self.temporizador.timeout.connect(self.cargar_lista)
        self.buscador.textChanged.connect(self.temporizador.start)
        self.filtro.currentIndexChanged.connect(self.cargar_lista)

        self.mensaje = Mensaje()

        # Tarjeta con la tabla
        self.tabla = QTableWidget(0, len(COLUMNAS))
        self.tabla.setHorizontalHeaderLabels([c.upper() for c in COLUMNAS])
        self.tabla.verticalHeader().setVisible(False)
        self.tabla.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.tabla.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.tabla.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.tabla.setShowGrid(False)
        self.tabla.setAlternatingRowColors(False)
        self.tabla.verticalHeader().setDefaultSectionSize(44)
        cabecera = self.tabla.horizontalHeader()
        cabecera.setDefaultAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
        cabecera.setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        for columna in range(1, len(COLUMNAS)):
            cabecera.setSectionResizeMode(columna, QHeaderView.ResizeMode.ResizeToContents)
        # Doble clic en un renglón = "Editar"
        self.tabla.cellDoubleClicked.connect(lambda fila, _columna: self.editar(self.piezas[fila]))

        self.vacio = QLabel()
        self.vacio.setObjectName("TextoGris")
        self.vacio.hide()

        titulo_tabla = QLabel("Existencias de refacciones")
        titulo_tabla.setObjectName("TituloTarjeta")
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
        diseno.addLayout(encabezado)
        diseno.addLayout(tarjetas)
        diseno.addLayout(filtros)
        diseno.addWidget(self.mensaje)
        diseno.addWidget(tarjeta_tabla, 1)

    # ---------- Carga ----------

    def showEvent(self, evento):
        # Cada vez que se muestra la pantalla, se piden los datos
        # (no cuando solo se restaura la ventana minimizada)
        super().showEvent(evento)
        if not evento.spontaneous():
            self.cargar()

    def _limpiar_error(self):
        if self.mensaje.tipo == "error":
            self.mensaje.mostrar("error", "")

    def cargar(self):
        """Pide el resumen y la lista. Devuelve True si las dos llegaron bien."""
        return self.cargar_resumen() and self.cargar_lista()

    def cargar_resumen(self):
        # Siempre del inventario completo: no cambia con la búsqueda
        try:
            with CursorEspera():
                resumen = self.cliente_api.resumen_inventario()
        except ErrorApi as error:
            self.mensaje.mostrar("error", error.detalle)
            return False
        # RN-05: valor del inventario calculado por el backend
        self.tarjeta_total.actualizar(
            resumen.total_piezas, f"Valor del inventario: {formato_dinero(resumen.valor_inventario)}"
        )
        self.tarjeta_suficiente.actualizar(resumen.suficiente)
        self.tarjeta_bajo.actualizar(resumen.bajo)
        self.tarjeta_critico.actualizar(resumen.critico)
        return True

    def cargar_lista(self):
        # La búsqueda y el filtro los resuelve el backend
        buscar = self.buscador.text()
        estado = self.filtro.currentData()
        try:
            with CursorEspera():
                self.piezas = self.cliente_api.listar_inventario(buscar=buscar, estado_stock=estado)
        except ErrorApi as error:
            self.mensaje.mostrar("error", error.detalle)
            return False
        self._limpiar_error()
        self._llenar_tabla(buscar.strip() != "" or estado != "")
        return True

    def _llenar_tabla(self, hay_busqueda):
        if not self.piezas:
            self.tabla.hide()
            self.vacio.setText(
                "No hay refacciones que coincidan con la búsqueda."
                if hay_busqueda
                else "Aún no hay refacciones registradas."
            )
            self.vacio.show()
            return

        self.vacio.hide()
        self.tabla.show()
        self.tabla.setRowCount(len(self.piezas))
        for fila, pieza in enumerate(self.piezas):
            producto = QTableWidgetItem(pieza.nombre)
            fuente = producto.font()
            fuente.setBold(True)
            producto.setFont(fuente)
            if pieza.descripcion:
                producto.setToolTip(pieza.descripcion)
            self.tabla.setItem(fila, 0, producto)
            self.tabla.setItem(fila, 1, QTableWidgetItem(texto_piezas(pieza.cantidad)))
            self.tabla.setItem(fila, 2, QTableWidgetItem(texto_piezas(pieza.stock_minimo)))
            self.tabla.setItem(fila, 3, QTableWidgetItem(formato_dinero(pieza.precio_unitario)))
            # RN-16: el nivel que manda la API
            self.tabla.setCellWidget(fila, 4, centrar(EtiquetaStock(pieza.estado_stock)))
            self.tabla.setCellWidget(fila, 5, self._crear_acciones(pieza))

    def _crear_acciones(self, pieza):
        editar = QPushButton("Editar")
        editar.setObjectName("BotonEnlace")
        editar.setCursor(Qt.CursorShape.PointingHandCursor)
        editar.clicked.connect(lambda: self.editar(pieza))
        eliminar = QPushButton("Eliminar")
        eliminar.setObjectName("BotonPeligro")
        eliminar.setCursor(Qt.CursorShape.PointingHandCursor)
        eliminar.clicked.connect(lambda: self.eliminar(pieza))

        contenedor = QWidget()
        diseno = QHBoxLayout(contenedor)
        diseno.setContentsMargins(4, 2, 4, 2)
        diseno.addWidget(editar)
        diseno.addWidget(eliminar)
        return contenedor

    # ---------- Acciones ----------

    def _abrir_dialogo(self, pieza=None):
        dialogo = DialogoRefaccion(self.cliente_api, pieza, self)
        if dialogo.exec() == DialogoRefaccion.DialogCode.Accepted:
            if self.cargar():
                self.mensaje.mostrar("exito", "Refacción guardada")

    def nueva(self):
        self._abrir_dialogo()

    def editar(self, pieza):
        self._abrir_dialogo(pieza)

    def eliminar(self, pieza):
        respuesta = QMessageBox.question(
            self,
            "Eliminar refacción",
            f'¿Eliminar "{pieza.nombre}"? Esta acción no se puede deshacer.',
        )
        if respuesta != QMessageBox.StandardButton.Yes:
            return
        try:
            with CursorEspera():
                self.cliente_api.eliminar_pieza(pieza.id_pieza)
        except ErrorApi as error:
            # Por ejemplo 409: la pieza ya se usó en citas
            self.mensaje.mostrar("error", error.detalle)
            return
        if self.cargar():
            self.mensaje.mostrar("exito", "Refacción eliminada")
