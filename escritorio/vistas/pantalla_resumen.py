# Resumen general del taller (como el mockup 02), la pantalla de inicio: cuatro tarjetas,
# las próximas citas de hoy y las alertas de inventario. Todo lo calcula el backend.
from PySide6.QtCore import Signal
from PySide6.QtWidgets import QDialog, QFrame, QHBoxLayout, QLabel, QVBoxLayout, QWidget

from vistas.componentes import (
    EtiquetaCita,
    EtiquetaStock,
    Mensaje,
    TarjetaResumen,
    boton,
    celda_botones,
    celda_texto,
    centrar,
    crear_tabla,
    ejecutar_con_espera,
    titulo_pagina,
)
from vistas.dialogo_cita import DialogoCita
from vistas.formato import formato_hora
from vistas.pantalla_citas import abrir_detalle


def plural(numero, singular, varios):
    return f"{numero} {singular if numero == 1 else varios}"


def tarjeta_con_titulo(titulo, subtitulo, boton_derecha):
    """Tarjeta blanca con título, subtítulo y un botón a la derecha; devuelve (tarjeta, diseño)."""
    etiqueta = QLabel(titulo)
    etiqueta.setObjectName("TituloTarjeta")
    sub = QLabel(subtitulo)
    sub.setObjectName("Ayuda")
    textos = QVBoxLayout()
    textos.setSpacing(0)
    textos.addWidget(etiqueta)
    textos.addWidget(sub)
    encabezado = QHBoxLayout()
    encabezado.addLayout(textos, 1)
    encabezado.addWidget(boton_derecha)

    tarjeta = QFrame()
    tarjeta.setObjectName("Tarjeta")
    diseno = QVBoxLayout(tarjeta)
    diseno.setContentsMargins(18, 16, 18, 16)
    diseno.addLayout(encabezado)
    return tarjeta, diseno


class PantallaResumen(QWidget):
    # La ventana principal cambia a la pantalla con ese nombre ("citas", "inventario"…)
    ir_a = Signal(str)

    def __init__(self, controladores, parent=None):
        super().__init__(parent)
        self.controladores = controladores
        self.citas = []

        # RN-06, RN-02, RN-16: los conteos vienen del backend
        self.tarjeta_taller = TarjetaResumen("Vehículos en taller", "Con servicio en proceso", "azul", simbolo="V")
        self.tarjeta_citas = TarjetaResumen("Citas de hoy", "", "naranja", simbolo="C")
        self.tarjeta_clientes = TarjetaResumen("Clientes registrados", "", "verde", simbolo="U")
        self.tarjeta_stock = TarjetaResumen("Stock bajo o crítico", "", "rojo", simbolo="!")
        tarjetas = QHBoxLayout()
        tarjetas.setSpacing(16)
        for tarjeta in (self.tarjeta_taller, self.tarjeta_citas, self.tarjeta_clientes, self.tarjeta_stock):
            tarjetas.addWidget(tarjeta, 1)

        self.mensaje = Mensaje()

        # Próximas citas de hoy
        tarjeta_citas, diseno_citas = tarjeta_con_titulo(
            "Próximas citas", "Agenda del día", boton("Ver agenda", "BotonEnlace", lambda: self.ir_a.emit("citas"))
        )
        self.tabla = crear_tabla(["Hora", "Cliente", "Vehículo", "Servicio", "Estado", "Acciones"], estirar=3)
        self.tabla.cellDoubleClicked.connect(lambda fila, _c: self.ver(self.citas[fila]))
        self.sin_citas = QLabel("No hay citas pendientes para hoy.")
        self.sin_citas.setObjectName("TextoGris")
        self.sin_citas.hide()
        diseno_citas.addWidget(self.sin_citas)
        diseno_citas.addWidget(self.tabla, 1)

        # Alertas de inventario
        tarjeta_alertas, diseno_alertas = tarjeta_con_titulo(
            "Alertas de inventario", "Productos que necesitan atención",
            boton("Ver inventario", "BotonEnlace", lambda: self.ir_a.emit("inventario")),
        )
        self.lista_alertas = QVBoxLayout()
        self.lista_alertas.setSpacing(10)
        diseno_alertas.addLayout(self.lista_alertas)
        diseno_alertas.addStretch(1)

        columnas = QHBoxLayout()
        columnas.setSpacing(20)
        columnas.addWidget(tarjeta_citas, 2)
        columnas.addWidget(tarjeta_alertas, 1)

        botones = QHBoxLayout()
        botones.addWidget(boton("Ver clientes", "BotonSecundario", lambda: self.ir_a.emit("clientes")))
        botones.addWidget(boton("Agendar cita", "BotonPrincipal", self.agendar))
        botones.addStretch(1)

        diseno = QVBoxLayout(self)
        diseno.setContentsMargins(28, 24, 28, 24)
        diseno.setSpacing(16)
        diseno.addLayout(titulo_pagina("Resumen general", "Vista rápida de la actividad del taller."))
        diseno.addLayout(tarjetas)
        diseno.addWidget(self.mensaje)
        diseno.addLayout(columnas, 1)
        diseno.addLayout(botones)

    # ---------- Carga ----------

    def showEvent(self, evento):
        # Se pide cada vez que se muestra la pantalla; no se actualiza solo
        super().showEvent(evento)
        if not evento.spontaneous():
            self.cargar()

    def cargar(self):
        resultado = ejecutar_con_espera(self.controladores.resumen.cargar, self.mensaje)
        if not resultado.exito:
            return False
        resumen = resultado.dato
        if self.mensaje.tipo == "error":
            self.mensaje.mostrar("error", "")

        self.tarjeta_taller.actualizar(resumen.vehiculos_en_taller)
        self.tarjeta_citas.actualizar(
            resumen.citas_hoy, plural(resumen.citas_hoy_pendientes, "pendiente", "pendientes")
        )
        self.tarjeta_clientes.actualizar(resumen.clientes_registrados, f"+{resumen.clientes_nuevos_mes} este mes")
        # RN-02, RN-16: stock bajo incluye a las críticas
        self.tarjeta_stock.actualizar(resumen.stock_bajo, f"{resumen.stock_critico} en nivel crítico")

        self.citas = resumen.proximas_citas
        self._llenar_citas()
        self._llenar_alertas(resumen.alertas_inventario)
        return True

    def _llenar_citas(self):
        self.sin_citas.setVisible(not self.citas)
        self.tabla.setVisible(bool(self.citas))
        self.tabla.setRowCount(len(self.citas))
        for fila, cita in enumerate(self.citas):
            vehiculo = cita.vehiculo
            self.tabla.setItem(fila, 0, celda_texto(formato_hora(cita.fecha), negritas=True))
            self.tabla.setItem(fila, 1, celda_texto(vehiculo.cliente.nombre))
            self.tabla.setItem(fila, 2, celda_texto(f"{vehiculo.marca} {vehiculo.modelo}"))
            self.tabla.setItem(fila, 3, celda_texto(cita.motivo, ayuda=cita.motivo))
            self.tabla.setCellWidget(fila, 4, centrar(EtiquetaCita(cita.estado)))
            self.tabla.setCellWidget(
                fila, 5, celda_botones([("Ver", "BotonEnlace", lambda _=False, c=cita: self.ver(c))])
            )

    def _llenar_alertas(self, piezas):
        # Se borran las alertas anteriores
        while self.lista_alertas.count():
            elemento = self.lista_alertas.takeAt(0)
            if elemento.widget() is not None:
                elemento.widget().deleteLater()
        if not piezas:
            vacio = QLabel("Todas las refacciones tienen stock suficiente.")
            vacio.setObjectName("TextoGris")
            self.lista_alertas.addWidget(vacio)
            return
        for pieza in piezas:
            nombre = QLabel(pieza.nombre)
            nombre.setObjectName("Etiqueta")
            cantidad = QLabel(plural(pieza.cantidad, "pieza", "piezas"))
            cantidad.setObjectName("Ayuda")
            textos = QVBoxLayout()
            textos.setSpacing(0)
            textos.addWidget(nombre)
            textos.addWidget(cantidad)
            renglon = QWidget()
            diseno = QHBoxLayout(renglon)
            diseno.setContentsMargins(0, 0, 0, 0)
            diseno.addLayout(textos, 1)
            # RN-16: el nivel que manda el backend
            diseno.addWidget(EtiquetaStock(pieza.estado_stock))
            self.lista_alertas.addWidget(renglon)

    # ---------- Acciones ----------

    def ver(self, cita):
        if abrir_detalle(self.controladores, cita.id_cita, self):
            self.cargar()

    def agendar(self):
        dialogo = DialogoCita(self.controladores, parent=self)
        if dialogo.exec() != QDialog.DialogCode.Accepted:
            return
        self.cargar()
        abrir_detalle(self.controladores, dialogo.cita_guardada.id_cita, self, aviso=dialogo.mensaje_exito)
        self.cargar()
