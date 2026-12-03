# CONTROLADOR · Resumen general de la pantalla de inicio. Todo lo calcula el backend.
from controladores.controlador_base import ControladorBase


# HERENCIA: ControladorResumen hereda de ControladorBase
class ControladorResumen(ControladorBase):
    def cargar(self):
        return self.ejecutar(self._acceso_datos.resumen_general)
