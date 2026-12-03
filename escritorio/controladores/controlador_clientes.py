# CONTROLADOR · Clientes: lista, alta y edición, baja lógica y reactivación.
from controladores.controlador_base import ControladorBase
from controladores.validaciones import revisar_cliente
from modelos.cliente import Cliente


# HERENCIA: ControladorClientes hereda de ControladorBase
class ControladorClientes(ControladorBase):
    def listar(self, buscar=None, incluir_inactivos=False):
        return self.ejecutar(self._acceso_datos.listar_clientes, buscar, incluir_inactivos)

    def listar_activos(self):
        return self.ejecutar(self._acceso_datos.listar_clientes)

    def guardar_cliente(self, campos, id_cliente=None):
        """campos: los textos del formulario. Valida, crea el Cliente y lo manda a la API."""
        errores = revisar_cliente(campos)
        if errores:
            return self.error_de_formulario(errores)

        def accion():
            # El correo es opcional: vacío se manda como None
            cliente = Cliente(id_cliente, campos["nombre"], campos["telefono"], campos.get("correo", "").strip() or None)
            if id_cliente is None:
                return self._acceso_datos.crear_cliente(cliente.a_diccionario())
            return self._acceso_datos.actualizar_cliente(id_cliente, cliente.a_diccionario())

        return self.ejecutar(accion, mensaje_exito="Cliente guardado")

    def dar_de_baja(self, cliente):
        # 409: el cliente tiene citas pendientes o en proceso (el backend lo decide)
        return self.ejecutar(
            self._acceso_datos.dar_de_baja_cliente, cliente.id_cliente, mensaje_exito="Cliente dado de baja"
        )

    def reactivar(self, cliente):
        return self.ejecutar(self._acceso_datos.reactivar_cliente, cliente.id_cliente, mensaje_exito="Cliente reactivado")

    def confirmacion_baja(self, cliente):
        return f'¿Dar de baja a "{self.texto_de(cliente)}"? Sus vehículos dejarán de aparecer en las listas.'
