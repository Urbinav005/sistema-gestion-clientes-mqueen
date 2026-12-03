# CONTROLADOR · Inicio y cierre de sesión del administrador, y el aviso de sesión vencida.
from controladores.controlador_base import MENSAJE_INESPERADO, ControladorBase, Resultado
from modelos.acceso_datos import ErrorApi


# HERENCIA: ControladorLogin hereda de ControladorBase
class ControladorLogin(ControladorBase):
    def iniciar_sesion(self, usuario, password):
        # Revisión rápida: no se llama a la API con campos vacíos
        errores = {}
        if usuario.strip() == "":
            errores["usuario"] = "El usuario es obligatorio"
        if password == "":
            errores["password"] = "La contraseña es obligatoria"
        if errores:
            return Resultado.error("", errores)
        # Aquí un 401 NO es sesión vencida: es "Usuario o contraseña incorrectos" y se muestra
        try:
            return Resultado.ok(self._acceso_datos.iniciar_sesion(usuario, password))
        except ErrorApi as error:
            errores = {e.get("campo"): e.get("mensaje", "") for e in error.errores}
            return Resultado.error(error.detalle, errores)
        except Exception:
            return Resultado.error(MENSAJE_INESPERADO)

    def cerrar_sesion(self):
        self._acceso_datos.cerrar_sesion()
        return Resultado.ok()

    def nombre_administrador(self):
        administrador = self._acceso_datos.administrador
        return administrador.nombre if administrador else "Administrador"

    def al_vencer_sesion(self, funcion):
        """Registra la función que la ventana principal llama cuando la API responde 401 (RN-13)."""
        self._acceso_datos.al_vencer_sesion = funcion
        return Resultado.ok()
