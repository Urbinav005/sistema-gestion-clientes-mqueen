# CONTROLADOR · Clase padre de los controladores y la respuesta uniforme que recibe la interfaz.
# ejecutar() atrapa cualquier error para que la aplicación nunca se cierre por un clic.
import traceback

from modelos.acceso_datos import ErrorApi

MENSAJE_INESPERADO = "Ocurrió un error inesperado"
MENSAJE_FORMULARIO = "Revisa los campos marcados"


class Resultado:
    """Respuesta de un controlador a la vista (atributos privados + getters)."""

    def __init__(self, exito, dato=None, mensaje="", errores=None, sesion_vencida=False):
        self.__exito = exito
        # Lo que devolvió el Modelo (una lista, una entidad…)
        self.__dato = dato
        # Texto para el usuario (éxito o error)
        self.__mensaje = mensaje or ""
        # {campo: mensaje} para mostrar bajo cada campo
        self.__errores = dict(errores or {})
        # RN-13: la API respondió 401 y la ventana principal regresa al login
        self.__sesion_vencida = sesion_vencida

    @property
    def exito(self):
        return self.__exito

    @property
    def dato(self):
        return self.__dato

    @property
    def mensaje(self):
        return self.__mensaje

    @property
    def errores(self):
        return dict(self.__errores)

    @property
    def sesion_vencida(self):
        return self.__sesion_vencida

    @staticmethod
    def ok(dato=None, mensaje=""):
        return Resultado(True, dato, mensaje)

    @staticmethod
    def error(mensaje="", errores=None, sesion_vencida=False):
        return Resultado(False, None, mensaje, errores, sesion_vencida)


class ControladorBase:
    """Lo que comparten todos los controladores: el acceso a datos y el manejo de errores."""

    def __init__(self, acceso_datos):
        # Protegido: solo los controladores hijos lo usan
        self._acceso_datos = acceso_datos

    def ejecutar(self, accion, *argumentos, mensaje_exito=None):
        """Llama a una acción del Modelo y convierte cualquier resultado en un Resultado."""
        try:
            return Resultado.ok(accion(*argumentos), mensaje_exito)
        except ErrorApi as error:
            if error.estado == 401:
                # RN-13: sin mensaje; la ventana principal regresa al login
                return Resultado.error(sesion_vencida=True)
            errores = {e.get("campo"): e.get("mensaje", "") for e in error.errores}
            return Resultado.error(error.detalle, errores)
        except ValueError as error:
            # Un setter del Modelo rechazó un valor
            return Resultado.error(str(error))
        except Exception:
            # Cualquier otro error: la aplicación no se cierra; el detalle queda en la consola
            traceback.print_exc()
            return Resultado.error(MENSAJE_INESPERADO)

    def error_de_formulario(self, errores):
        """Resultado de error con los errores de validaciones.py, sin llamar al Modelo."""
        return Resultado.error(MENSAJE_FORMULARIO, errores)

    def texto_de(self, entidad):
        # POLIMORFISMO: funciona con cualquier hija de Entidad; cada una se describe a su manera
        return entidad.describir()
