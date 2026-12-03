# CONTROLADOR · Crea los seis controladores con el mismo acceso a datos y los entrega a la interfaz.
# Hay una sola instancia, creada en main.py.
from controladores.controlador_citas import ControladorCitas
from controladores.controlador_clientes import ControladorClientes
from controladores.controlador_inventario import ControladorInventario
from controladores.controlador_login import ControladorLogin
from controladores.controlador_resumen import ControladorResumen
from controladores.controlador_vehiculos import ControladorVehiculos


class Controladores:
    def __init__(self, acceso_datos):
        self.__login = ControladorLogin(acceso_datos)
        self.__inventario = ControladorInventario(acceso_datos)
        self.__clientes = ControladorClientes(acceso_datos)
        self.__vehiculos = ControladorVehiculos(acceso_datos)
        self.__citas = ControladorCitas(acceso_datos)
        self.__resumen = ControladorResumen(acceso_datos)

    # Getters de solo lectura: nadie puede reemplazar un controlador desde fuera

    @property
    def login(self):
        return self.__login

    @property
    def inventario(self):
        return self.__inventario

    @property
    def clientes(self):
        return self.__clientes

    @property
    def vehiculos(self):
        return self.__vehiculos

    @property
    def citas(self):
        return self.__citas

    @property
    def resumen(self):
        return self.__resumen
