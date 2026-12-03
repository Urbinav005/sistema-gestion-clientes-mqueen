# CONTROLADOR · Vehículos: lista, alta y edición, baja lógica, reactivación e historial de citas.
from controladores.controlador_base import ControladorBase
from controladores.validaciones import revisar_vehiculo
from modelos.vehiculo import Vehiculo


def entero_opcional(texto):
    """Vacío → None; si no, el número entero."""
    limpio = texto.strip()
    return None if limpio == "" else int(limpio)


# HERENCIA: ControladorVehiculos hereda de ControladorBase
class ControladorVehiculos(ControladorBase):
    def listar(self, buscar=None, id_cliente=None, incluir_inactivos=False):
        return self.ejecutar(self._acceso_datos.listar_vehiculos, buscar, id_cliente, incluir_inactivos)

    def obtener(self, id_vehiculo):
        return self.ejecutar(self._acceso_datos.obtener_vehiculo, id_vehiculo)

    def historial(self, id_vehiculo):
        # RF-12: todas las citas del vehículo, la más reciente primero
        return self.ejecutar(self._acceso_datos.historial_vehiculo, id_vehiculo)

    def guardar_vehiculo(self, campos, id_vehiculo=None):
        """campos: los textos del formulario (y el id del cliente elegido). Valida y manda a la API."""
        # RN-12: todo vehículo pertenece a un cliente
        errores = revisar_vehiculo(campos)
        if errores:
            return self.error_de_formulario(errores)

        def accion():
            # Los setters de Vehiculo revisan el año y el kilometraje
            vehiculo = Vehiculo(
                id_vehiculo,
                campos["placas"],
                campos["marca"],
                campos["modelo"],
                entero_opcional(campos.get("anio", "")),
                None,
                int(campos["id_cliente"]),
                entero_opcional(campos.get("kilometraje", "")),
            )
            if id_vehiculo is None:
                return self._acceso_datos.crear_vehiculo(vehiculo.a_diccionario())
            return self._acceso_datos.actualizar_vehiculo(id_vehiculo, vehiculo.a_diccionario())

        return self.ejecutar(accion, mensaje_exito="Vehículo guardado")

    def dar_de_baja(self, vehiculo):
        # 409: el vehículo tiene citas pendientes o en proceso (el backend lo decide)
        return self.ejecutar(
            self._acceso_datos.dar_de_baja_vehiculo, vehiculo.id_vehiculo, mensaje_exito="Vehículo dado de baja"
        )

    def reactivar(self, vehiculo):
        return self.ejecutar(
            self._acceso_datos.reactivar_vehiculo, vehiculo.id_vehiculo, mensaje_exito="Vehículo reactivado"
        )

    def confirmacion_baja(self, vehiculo):
        return f"¿Dar de baja el vehículo {self.texto_de(vehiculo)}?"
