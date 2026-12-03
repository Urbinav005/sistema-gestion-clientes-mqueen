# Detalle de una cita y su ticket: datos, cambio de estado, refacciones usadas (agregar y quitar),
# totales e impresión. Todo sale del ticket que calcula el backend; aquí no se suma nada.
from html import escape

from PySide6.QtCore import QTimer
from PySide6.QtGui import QTextDocument
from PySide6.QtPrintSupport import QPrintDialog, QPrinter
from PySide6.QtWidgets import (
    QComboBox,
    QDialog,
    QFrame,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QMessageBox,
    QSpinBox,
    QVBoxLayout,
)

from vistas.componentes import (
    EtiquetaCita,
    Mensaje,
    boton,
    celda_botones,
    celda_texto,
    crear_tabla,
    ejecutar_con_espera,
)
from vistas.dialogo_cita import DialogoCita
from vistas.estilos import TONOS
from vistas.formato import formato_dinero, formato_fecha, formato_hora

ESTADOS_ABIERTOS = ("Pendiente", "En proceso")
TOPE_CANTIDAD = 999999


class DialogoDetalleCita(QDialog):
    def __init__(self, controladores, id_cita, parent=None, aviso=None):
        super().__init__(parent)
        self.controladores = controladores
        self.id_cita = id_cita
        self.ticket = None
        # Quien abrió el diálogo recarga su lista si hubo cambios
        self.hubo_cambios = False
        self.setModal(True)
        self.setWindowTitle(f"Cita #{id_cita}")
        self.resize(900, 680)

        # Encabezado
        self.titulo = QLabel(f"Cita #{id_cita}")
        self.titulo.setObjectName("Titulo")
        self.etiqueta_estado = EtiquetaCita("Pendiente")
        encabezado = QHBoxLayout()
        encabezado.addWidget(self.titulo)
        encabezado.addWidget(self.etiqueta_estado)
        encabezado.addStretch(1)

        self.mensaje = Mensaje()

        # Datos de la cita
        self.dato_fecha = QLabel()
        self.dato_cliente = QLabel()
        self.dato_vehiculo = QLabel()
        self.dato_motivo = QLabel()
        self.dato_motivo.setWordWrap(True)
        datos = QGridLayout()
        datos.setHorizontalSpacing(24)
        for posicion, (texto, valor) in enumerate(
            [("FECHA Y HORA", self.dato_fecha), ("CLIENTE", self.dato_cliente),
             ("VEHÍCULO", self.dato_vehiculo), ("MOTIVO", self.dato_motivo)]
        ):
            etiqueta = QLabel(texto)
            etiqueta.setObjectName("Ayuda")
            fila, columna = divmod(posicion, 2)
            datos.addWidget(etiqueta, fila * 2, columna)
            datos.addWidget(valor, fila * 2 + 1, columna)

        # RN-11: botones según el estado
        self.boton_iniciar = boton("Iniciar servicio", "BotonPrincipal", self.iniciar)
        self.boton_terminar = boton("Terminar servicio", "BotonPrincipal", self.terminar)
        self.boton_editar = boton("Editar datos", "BotonSecundario", self.editar)
        self.boton_cancelar = boton("Cancelar cita", "BotonSecundario", self.cancelar)
        self.nota_cerrada = QLabel()
        self.nota_cerrada.setObjectName("Nota")
        acciones = QHBoxLayout()
        for control in (self.boton_iniciar, self.boton_terminar, self.boton_editar, self.boton_cancelar, self.nota_cerrada):
            acciones.addWidget(control)
        acciones.addStretch(1)

        tarjeta_datos = QFrame()
        tarjeta_datos.setObjectName("Tarjeta")
        diseno_datos = QVBoxLayout(tarjeta_datos)
        diseno_datos.setContentsMargins(18, 14, 18, 14)
        diseno_datos.addLayout(datos)
        diseno_datos.addSpacing(8)
        diseno_datos.addLayout(acciones)

        # Refacciones usadas
        titulo_piezas = QLabel("Refacciones usadas")
        titulo_piezas.setObjectName("TituloTarjeta")
        self.tabla = crear_tabla(["Refacción", "Cantidad", "Precio unitario", "Importe", "Acciones"])
        self.sin_renglones = QLabel("Todavía no se registran refacciones.")
        self.sin_renglones.setObjectName("TextoGris")

        # Agregar una refacción (solo con la cita abierta)
        self.piezas = QComboBox()
        self.piezas.setMinimumWidth(380)
        self.cantidad = QSpinBox()
        self.cantidad.setRange(1, TOPE_CANTIDAD)
        self.boton_agregar = boton("Agregar", "BotonPrincipal", self.agregar)
        self.error_pieza = QLabel()
        self.error_pieza.setObjectName("ErrorCampo")
        self.error_cantidad = QLabel()
        self.error_cantidad.setObjectName("ErrorCampo")
        self.aviso_stock = QLabel()
        self.aviso_stock.setWordWrap(True)
        self.aviso_stock.hide()
        self.zona_agregar = QFrame()
        zona = QGridLayout(self.zona_agregar)
        zona.setContentsMargins(0, 8, 0, 0)
        zona.addWidget(QLabel("Refacción"), 0, 0)
        zona.addWidget(QLabel("Cantidad"), 0, 1)
        zona.addWidget(self.piezas, 1, 0)
        zona.addWidget(self.cantidad, 1, 1)
        zona.addWidget(self.boton_agregar, 1, 2)
        zona.addWidget(self.error_pieza, 2, 0)
        zona.addWidget(self.error_cantidad, 2, 1, 1, 2)
        zona.setColumnStretch(0, 1)

        # RN-09: los totales los calcula el backend
        self.total_piezas = QLabel()
        self.total_mano_obra = QLabel()
        self.total = QLabel()
        self.total.setStyleSheet("font-size: 20px; font-weight: 700;")
        totales = QGridLayout()
        totales.setColumnStretch(0, 1)
        for fila, (texto, valor) in enumerate(
            [("Refacciones", self.total_piezas), ("Mano de obra", self.total_mano_obra), ("Total", self.total)]
        ):
            etiqueta = QLabel(texto)
            if texto == "Total":
                etiqueta.setStyleSheet("font-size: 20px; font-weight: 700;")
            else:
                etiqueta.setObjectName("TextoGris")
            totales.addWidget(etiqueta, fila, 1)
            totales.addWidget(valor, fila, 2)
        self.nota_cancelada = QLabel("Cita cancelada: las piezas regresaron al inventario y no se cobra nada.")
        self.nota_cancelada.setObjectName("Nota")

        tarjeta_piezas = QFrame()
        tarjeta_piezas.setObjectName("Tarjeta")
        diseno_piezas = QVBoxLayout(tarjeta_piezas)
        diseno_piezas.setContentsMargins(18, 14, 18, 14)
        diseno_piezas.addWidget(titulo_piezas)
        diseno_piezas.addWidget(self.sin_renglones)
        diseno_piezas.addWidget(self.tabla, 1)
        diseno_piezas.addWidget(self.zona_agregar)
        diseno_piezas.addWidget(self.aviso_stock)
        diseno_piezas.addLayout(totales)
        diseno_piezas.addWidget(self.nota_cancelada)

        botones = QHBoxLayout()
        botones.addStretch(1)
        botones.addWidget(boton("Imprimir ticket", "BotonSecundario", self.imprimir))
        botones.addWidget(boton("Cerrar", "BotonSecundario", self.accept))

        diseno = QVBoxLayout(self)
        diseno.setContentsMargins(24, 20, 24, 20)
        diseno.setSpacing(12)
        diseno.addLayout(encabezado)
        diseno.addWidget(self.mensaje)
        diseno.addWidget(tarjeta_datos)
        diseno.addWidget(tarjeta_piezas, 1)
        diseno.addLayout(botones)

        # Hasta que llegue el ticket no se muestran acciones
        for control in (self.boton_iniciar, self.boton_terminar, self.boton_editar, self.boton_cancelar,
                        self.nota_cerrada, self.zona_agregar, self.tabla, self.nota_cancelada):
            control.hide()

        if self.cargar() and aviso:
            self.mensaje.mostrar("exito", aviso)

    # ---------- Carga ----------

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
        """Pide el ticket y el inventario y vuelve a pintar todo. Devuelve True si salió bien."""
        correcto, ticket = self._llamar(self.controladores.citas.ticket, self.id_cita)
        if not correcto:
            return False
        self.ticket = ticket
        self._pintar()
        if self._abierta():
            return self._cargar_piezas()
        return True

    def _cargar_piezas(self):
        # RN-07: la lista muestra la existencia actual después de agregar o quitar
        correcto, piezas = self._llamar(self.controladores.citas.piezas_disponibles)
        if not correcto:
            return False
        elegida = self.piezas.currentData()
        self.piezas.clear()
        self.piezas.addItem("Selecciona una refacción", None)
        for pieza in piezas:
            texto = f"{pieza.nombre} — {pieza.cantidad} disponibles — {formato_dinero(pieza.precio_unitario)}"
            self.piezas.addItem(texto, pieza.id_pieza)
        indice = self.piezas.findData(elegida)
        self.piezas.setCurrentIndex(max(indice, 0))
        return True

    def _abierta(self):
        # RN-11: Terminada y Cancelada quedan cerradas
        return self.ticket is not None and self.ticket.estado in ESTADOS_ABIERTOS

    def _pintar(self):
        ticket = self.ticket
        vehiculo = ticket.vehiculo
        self.etiqueta_estado.cambiar(ticket.estado)
        self.dato_fecha.setText(f"{formato_fecha(ticket.fecha)}, {formato_hora(ticket.fecha)}")
        self.dato_cliente.setText(f"{vehiculo.cliente.nombre} · {vehiculo.cliente.telefono}")
        anio = f" {vehiculo.anio}" if vehiculo.anio else ""
        self.dato_vehiculo.setText(f"{vehiculo.marca} {vehiculo.modelo}{anio} · {vehiculo.placas}")
        self.dato_motivo.setText(ticket.motivo)

        abierta = self._abierta()
        self.boton_iniciar.setVisible(ticket.estado == "Pendiente")
        self.boton_terminar.setVisible(ticket.estado == "En proceso")
        self.boton_editar.setVisible(abierta)
        self.boton_cancelar.setVisible(abierta)
        self.nota_cerrada.setVisible(not abierta)
        self.nota_cerrada.setText(f"Esta cita está {ticket.estado} y ya no se puede modificar.")
        self.zona_agregar.setVisible(abierta)
        if not abierta:
            self.aviso_stock.hide()

        renglones = ticket.renglones
        self.sin_renglones.setVisible(not renglones)
        self.tabla.setVisible(bool(renglones))
        self.tabla.setColumnHidden(4, not abierta)
        self.tabla.setRowCount(len(renglones))
        for fila, renglon in enumerate(renglones):
            self.tabla.setItem(fila, 0, celda_texto(renglon.nombre, negritas=True))
            self.tabla.setItem(fila, 1, celda_texto(str(renglon.cantidad)))
            # RN-08: el precio congelado del renglón, no el del inventario
            self.tabla.setItem(fila, 2, celda_texto(formato_dinero(renglon.precio_unitario)))
            self.tabla.setItem(fila, 3, celda_texto(formato_dinero(renglon.importe)))
            self.tabla.setCellWidget(
                fila, 4, celda_botones([("Quitar", "BotonPeligro", lambda _=False, r=renglon: self.quitar(r))])
            )

        # RN-09: lo que manda el backend, sin sumar nada aquí
        self.total_piezas.setText(formato_dinero(ticket.subtotal_piezas))
        self.total_mano_obra.setText(formato_dinero(ticket.costo_mano_obra or 0))
        self.total.setText(formato_dinero(ticket.total))
        # RN-10: una cita cancelada no cobra nada
        self.nota_cancelada.setVisible(ticket.estado == "Cancelada")

    # ---------- Cambios de estado ----------

    def _cambiar_estado(self, estado, pregunta=None):
        if pregunta and QMessageBox.question(self, self.windowTitle(), pregunta) != QMessageBox.StandardButton.Yes:
            return
        self.mensaje.mostrar("error", "")
        correcto, _ = self._llamar(self.controladores.citas.cambiar_estado, self.id_cita, estado)
        if correcto:
            self.hubo_cambios = True
            self.cargar()

    def iniciar(self):
        self._cambiar_estado("En proceso")

    def terminar(self):
        self._cambiar_estado(
            "Terminada", "¿Terminar el servicio? La cita quedará cerrada y ya no se podrá modificar."
        )

    def cancelar(self):
        # RN-10: al cancelar, las piezas regresan al inventario
        self._cambiar_estado("Cancelada", "¿Cancelar la cita? Las piezas registradas regresarán al inventario.")

    def editar(self):
        dialogo = DialogoCita(self.controladores, self.ticket, self)
        if dialogo.exec() == QDialog.DialogCode.Accepted:
            self.hubo_cambios = True
            if self.cargar():
                self.mensaje.mostrar("exito", dialogo.mensaje_exito)

    # ---------- Refacciones ----------

    def agregar(self):
        self.mensaje.mostrar("error", "")
        self.aviso_stock.hide()
        id_pieza = self.piezas.currentData()
        self.error_pieza.setText("" if id_pieza is not None else "Selecciona una refacción")
        self.error_cantidad.setText("")
        if id_pieza is None:
            return

        self.boton_agregar.setEnabled(False)
        correcto, resultado = self._llamar(
            self.controladores.citas.agregar_pieza, self.id_cita, id_pieza, self.cantidad.value()
        )
        self.boton_agregar.setEnabled(True)
        if not correcto:
            # RN-01: "Stock insuficiente: solo hay N" va bajo la cantidad
            por_campo = resultado.errores
            if por_campo:
                self.mensaje.mostrar("error", "")
                self.error_cantidad.setText(por_campo.get("cantidad", ""))
                self.error_pieza.setText(por_campo.get("id_pieza", ""))
            return

        # La respuesta ya es el ticket nuevo
        self.hubo_cambios = True
        self.ticket = resultado
        self._pintar()
        self.cantidad.setValue(1)
        if resultado.aviso:
            # RN-02: aviso de stock bajo en una nota amarilla
            fondo, color = TONOS["amarillo"]
            self.aviso_stock.setStyleSheet(
                f"background: {fondo}; color: {color}; border-radius: 8px; padding: 8px 12px;"
            )
            self.aviso_stock.setText(resultado.aviso)
            self.aviso_stock.show()
        self._cargar_piezas()

    def quitar(self, renglon):
        pregunta = f'¿Quitar "{renglon.nombre}" de la cita? Regresará al inventario.'
        if QMessageBox.question(self, self.windowTitle(), pregunta) != QMessageBox.StandardButton.Yes:
            return
        self.mensaje.mostrar("error", "")
        self.aviso_stock.hide()
        correcto, ticket = self._llamar(self.controladores.citas.quitar_pieza, self.id_cita, renglon.id_pieza)
        if correcto:
            self.hubo_cambios = True
            self.ticket = ticket
            self._pintar()
            self._cargar_piezas()

    # ---------- Impresión ----------

    def html_del_ticket(self):
        """El ticket en HTML: encabezado, datos, renglones y totales (sin botones)."""
        t = self.ticket
        v = t.vehiculo
        anio = f" {v.anio}" if v.anio else ""
        filas = "".join(
            f"<tr><td>{escape(r.nombre)}</td><td align='right'>{r.cantidad}</td>"
            f"<td align='right'>{formato_dinero(r.precio_unitario)}</td>"
            f"<td align='right'>{formato_dinero(r.importe)}</td></tr>"
            for r in t.renglones
        ) or "<tr><td colspan='4'>Sin refacciones.</td></tr>"
        nota = (
            "<p><i>Cita cancelada: las piezas regresaron al inventario y no se cobra nada.</i></p>"
            if t.estado == "Cancelada"
            else ""
        )
        return f"""
        <h2>Taller Auto Green</h2>
        <p>Ticket de servicio · Cita #{t.id_cita} · {escape(t.estado)}</p>
        <p><b>Fecha:</b> {formato_fecha(t.fecha)}, {formato_hora(t.fecha)}<br>
        <b>Cliente:</b> {escape(v.cliente.nombre)} · {escape(v.cliente.telefono)}<br>
        <b>Vehículo:</b> {escape(v.marca)} {escape(v.modelo)}{anio} · {escape(v.placas)}<br>
        <b>Motivo:</b> {escape(t.motivo)}</p>
        <table width='100%' cellspacing='0' cellpadding='4' border='1'>
          <tr><th align='left'>Refacción</th><th align='right'>Cantidad</th>
              <th align='right'>Precio unitario</th><th align='right'>Importe</th></tr>
          {filas}
        </table>
        <p align='right'>Refacciones: {formato_dinero(t.subtotal_piezas)}<br>
        Mano de obra: {formato_dinero(t.costo_mano_obra or 0)}<br>
        <b>Total: {formato_dinero(t.total)}</b></p>
        {nota}
        """

    def imprimir(self):
        if self.ticket is None:
            return
        impresora = QPrinter()
        dialogo = QPrintDialog(impresora, self)
        # Con "Microsoft Print to PDF" el ticket también se guarda como PDF
        if dialogo.exec() == QDialog.DialogCode.Accepted:
            documento = QTextDocument()
            documento.setHtml(self.html_del_ticket())
            documento.print_(impresora)
