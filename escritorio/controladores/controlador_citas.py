# CONTROLADOR · Citas: agenda del día (ordenada por hora), alta y edición, cambios de estado,
# ticket y refacciones usadas. Las fechas se arman en hora local y sin zona.
from decimal import Decimal

from controladores.controlador_base import ControladorBase
from controladores.fechas import armar_fecha, fecha_para_api
from controladores.validaciones import revisar_cita
from modelos.cita import ESTADOS_CITA, Cita

LARGO_MOTIVO = 255


# HERENCIA: ControladorCitas hereda de ControladorBase
class ControladorCitas(ControladorBase):
    def listar_del_dia(self, dia, estado=None):
        def accion():
            citas = self._acceso_datos.listar_citas(fecha_para_api(dia), estado)
            # El backend las manda de la más reciente a la más antigua; la agenda va por hora
            return sorted(citas, key=lambda cita: cita.fecha)

        return self.ejecutar(accion)

    def estados(self):
        # RN-06: la única lista de estados está en el Modelo
        return ESTADOS_CITA

    def guardar_cita(self, campos, ticket=None):
        """campos: cliente, vehículo, fecha ("2026-12-05"), hora ("19:30"), motivo y costo, como textos."""
        es_edicion = ticket is not None
        errores = revisar_cita(campos, es_edicion)
        if errores:
            return self.error_de_formulario(errores)

        def accion():
            costo = campos.get("costo_mano_obra", "").strip()
            # Los setters de Cita revisan la fecha sin zona, el motivo, el costo y el estado (RN-06)
            cita = Cita(
                ticket.id_cita if es_edicion else None,
                # Al editar no se manda id_vehiculo: el backend no deja cambiarlo
                None if es_edicion else int(campos["id_vehiculo"]),
                armar_fecha(campos["fecha"], campos["hora"]),
                campos["motivo"].strip()[:LARGO_MOTIVO],
                ticket.estado if es_edicion else "Pendiente",
                # El dinero va como Decimal en el modelo y como texto a la API; vacío cuenta como 0
                Decimal(costo) if costo else Decimal("0"),
            )
            if es_edicion:
                return self._acceso_datos.actualizar_cita(ticket.id_cita, cita.a_diccionario())
            return self._acceso_datos.crear_cita(cita.a_diccionario())

        return self.ejecutar(accion, mensaje_exito="Cita guardada")

    def cambiar_estado(self, id_cita, estado):
        # RN-06, RN-10, RN-11: el backend decide qué cambios se permiten
        return self.ejecutar(self._acceso_datos.cambiar_estado_cita, id_cita, estado)

    def ticket(self, id_cita):
        # RN-09: el ticket ya trae los totales calculados
        return self.ejecutar(self._acceso_datos.ticket_cita, id_cita)

    def piezas_disponibles(self):
        # RN-07: la existencia actual de cada pieza
        return self.ejecutar(self._acceso_datos.listar_inventario)

    def agregar_pieza(self, id_cita, id_pieza, cantidad):
        # RN-01, RN-07: el backend descuenta el stock en una sola transacción
        return self.ejecutar(self._acceso_datos.agregar_pieza_cita, id_cita, id_pieza, cantidad)

    def quitar_pieza(self, id_cita, id_pieza):
        return self.ejecutar(self._acceso_datos.quitar_pieza_cita, id_cita, id_pieza)
