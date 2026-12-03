# MODELO · Capa de acceso a datos de la aplicación de escritorio.
# La conexión física a PostgreSQL vive en backend/app/db.py (SQLAlchemy + psycopg 3);
# el escritorio llega a esos datos por la API del backend, y esta es la única clase que habla con ella.
import json
import urllib.error
import urllib.parse
import urllib.request

from configuracion import URL_API
from modelos.administrador import Administrador
from modelos.cita import Cita, Ticket
from modelos.cliente import Cliente
from modelos.pieza import Pieza, ResumenInventario
from modelos.resumen import ResumenGeneral
from modelos.vehiculo import Vehiculo

TIEMPO_LIMITE = 10
MENSAJE_SIN_CONEXION = "No se pudo conectar con el servidor. Revisa que el backend esté encendido."
MENSAJE_INESPERADO = "Ocurrió un error inesperado"


class ErrorApi(Exception):
    """Error de la API: estado HTTP (0 si no hubo conexión), detalle y errores por campo."""

    def __init__(self, estado, detalle, errores=None):
        super().__init__(detalle)
        self.estado = estado
        self.detalle = detalle
        self.errores = errores or []


def enviar_http(metodo, url, cabeceras, cuerpo):
    """La única función que toca la red. Devuelve (estado, texto de la respuesta)."""
    peticion = urllib.request.Request(url, data=cuerpo, headers=cabeceras, method=metodo)
    try:
        with urllib.request.urlopen(peticion, timeout=TIEMPO_LIMITE) as respuesta:
            return respuesta.status, respuesta.read().decode("utf-8")
    except urllib.error.HTTPError as error:
        # La API sí respondió, pero con un código de error (400, 401, 404…)
        return error.code, error.read().decode("utf-8")
    except (urllib.error.URLError, ConnectionError, TimeoutError):
        # Backend apagado o sin red
        raise ErrorApi(0, MENSAJE_SIN_CONEXION, [])


class ClienteApi:
    """Habla con la API del taller y guarda la sesión del administrador (solo en memoria)."""

    def __init__(self, url_base=URL_API, enviar=enviar_http):
        self.url_base = url_base
        # En las pruebas, enviar es una función falsa que no toca la red
        self.enviar = enviar
        self.token = None
        self.administrador = None
        # Función que registra la ventana principal para regresar al login
        self.al_vencer_sesion = None

    def _pedir(self, metodo, ruta, cuerpo=None, parametros=None):
        url = self.url_base + ruta
        if parametros:
            # Solo los parámetros que traen algo; True va como "true" y False no se manda (igual que la web)
            con_valor = {}
            for nombre, valor in parametros.items():
                if valor is True:
                    con_valor[nombre] = "true"
                elif valor is not None and valor is not False and str(valor).strip() != "":
                    con_valor[nombre] = valor
            if con_valor:
                url += "?" + urllib.parse.urlencode(con_valor)

        cabeceras = {"Accept": "application/json"}
        datos_cuerpo = None
        if cuerpo is not None:
            cabeceras["Content-Type"] = "application/json"
            datos_cuerpo = json.dumps(cuerpo).encode("utf-8")
        if self.token:
            cabeceras["Authorization"] = f"Bearer {self.token}"

        estado, texto = self.enviar(metodo, url, cabeceras, datos_cuerpo)

        if estado == 204:
            return None

        try:
            datos = json.loads(texto)
        except (TypeError, ValueError):
            datos = None

        if 200 <= estado <= 299:
            return datos

        detalle = MENSAJE_INESPERADO
        errores = []
        if isinstance(datos, dict):
            if isinstance(datos.get("detail"), str):
                detalle = datos["detail"]
            if isinstance(datos.get("errores"), list):
                errores = datos["errores"]

        # RN-13: con la sesión vencida o inválida se regresa al login
        if estado == 401 and ruta != "/auth/login":
            self.token = None
            self.administrador = None
            if self.al_vencer_sesion is not None:
                self.al_vencer_sesion(detalle)

        raise ErrorApi(estado, detalle, errores)

    # ---------- Sesión ----------

    def iniciar_sesion(self, usuario, password):
        datos = self._pedir("POST", "/auth/login", {"usuario": usuario, "password": password})
        # La contraseña nunca se guarda: solo el token y el administrador
        self.token = datos["token"]
        self.administrador = Administrador.desde_json(datos["administrador"])
        return self.administrador

    def cerrar_sesion(self):
        self.token = None
        self.administrador = None

    def quien_soy(self):
        return Administrador.desde_json(self._pedir("GET", "/auth/yo"))

    # ---------- Inventario ----------

    def listar_inventario(self, buscar=None, estado_stock=None):
        datos = self._pedir(
            "GET",
            "/inventario",
            parametros={"buscar": buscar, "estado_stock": estado_stock},
        )
        return [Pieza.desde_json(pieza) for pieza in datos]

    def resumen_inventario(self):
        return ResumenInventario.desde_json(self._pedir("GET", "/inventario/resumen"))

    def obtener_pieza(self, id_pieza):
        return Pieza.desde_json(self._pedir("GET", f"/inventario/{int(id_pieza)}"))

    def crear_pieza(self, datos):
        # datos: cantidad y stock_minimo como int, precio_unitario como texto
        return Pieza.desde_json(self._pedir("POST", "/inventario", datos))

    def actualizar_pieza(self, id_pieza, datos):
        return Pieza.desde_json(self._pedir("PUT", f"/inventario/{int(id_pieza)}", datos))

    def eliminar_pieza(self, id_pieza):
        return self._pedir("DELETE", f"/inventario/{int(id_pieza)}")

    # ---------- Clientes ----------

    def listar_clientes(self, buscar=None, incluir_inactivos=False):
        datos = self._pedir(
            "GET", "/clientes", parametros={"buscar": buscar, "incluir_inactivos": incluir_inactivos}
        )
        return [Cliente.desde_json(cliente) for cliente in datos]

    def obtener_cliente(self, id_cliente):
        return Cliente.desde_json(self._pedir("GET", f"/clientes/{int(id_cliente)}"))

    def crear_cliente(self, datos):
        # datos: nombre, telefono y correo (o None)
        return Cliente.desde_json(self._pedir("POST", "/clientes", datos))

    def actualizar_cliente(self, id_cliente, datos):
        return Cliente.desde_json(self._pedir("PUT", f"/clientes/{int(id_cliente)}", datos))

    def dar_de_baja_cliente(self, id_cliente):
        # Baja lógica: el backend no borra nada
        return self._pedir("DELETE", f"/clientes/{int(id_cliente)}")

    def reactivar_cliente(self, id_cliente):
        return Cliente.desde_json(self._pedir("POST", f"/clientes/{int(id_cliente)}/reactivar"))

    # ---------- Vehículos ----------

    def listar_vehiculos(self, buscar=None, id_cliente=None, incluir_inactivos=False):
        parametros = {"buscar": buscar, "id_cliente": id_cliente, "incluir_inactivos": incluir_inactivos}
        datos = self._pedir("GET", "/vehiculos", parametros=parametros)
        return [Vehiculo.desde_json(vehiculo) for vehiculo in datos]

    def obtener_vehiculo(self, id_vehiculo):
        return Vehiculo.desde_json(self._pedir("GET", f"/vehiculos/{int(id_vehiculo)}"))

    def historial_vehiculo(self, id_vehiculo):
        # RF-12: todas las citas del vehículo
        datos = self._pedir("GET", f"/vehiculos/{int(id_vehiculo)}/historial")
        return [Cita.desde_json(cita) for cita in datos]

    def crear_vehiculo(self, datos):
        # datos: id_cliente (int), placas, marca, modelo, anio y kilometraje (int o None)
        return Vehiculo.desde_json(self._pedir("POST", "/vehiculos", datos))

    def actualizar_vehiculo(self, id_vehiculo, datos):
        return Vehiculo.desde_json(self._pedir("PUT", f"/vehiculos/{int(id_vehiculo)}", datos))

    def dar_de_baja_vehiculo(self, id_vehiculo):
        return self._pedir("DELETE", f"/vehiculos/{int(id_vehiculo)}")

    def reactivar_vehiculo(self, id_vehiculo):
        return Vehiculo.desde_json(self._pedir("POST", f"/vehiculos/{int(id_vehiculo)}/reactivar"))

    # ---------- Citas ----------

    def listar_citas(self, fecha=None, estado=None):
        datos = self._pedir("GET", "/citas", parametros={"fecha": fecha, "estado": estado})
        return [Cita.desde_json(cita) for cita in datos]

    def crear_cita(self, datos):
        # datos: id_vehiculo (int), fecha en hora local sin zona, motivo y costo_mano_obra como texto
        return Cita.desde_json(self._pedir("POST", "/citas", datos))

    def actualizar_cita(self, id_cita, datos):
        return Cita.desde_json(self._pedir("PUT", f"/citas/{int(id_cita)}", datos))

    def cambiar_estado_cita(self, id_cita, estado):
        # RN-06, RN-10, RN-11: el backend decide qué cambios se permiten
        return Cita.desde_json(self._pedir("PUT", f"/citas/{int(id_cita)}/estado", {"estado": estado}))

    def ticket_cita(self, id_cita):
        # RN-09: el ticket ya trae los totales calculados
        return Ticket.desde_json(self._pedir("GET", f"/citas/{int(id_cita)}/ticket"))

    def agregar_pieza_cita(self, id_cita, id_pieza, cantidad):
        # RN-01, RN-07: el backend descuenta el stock en una sola transacción
        cuerpo = {"id_pieza": int(id_pieza), "cantidad": int(cantidad)}
        return Ticket.desde_json(self._pedir("POST", f"/citas/{int(id_cita)}/piezas", cuerpo))

    def quitar_pieza_cita(self, id_cita, id_pieza):
        ruta = f"/citas/{int(id_cita)}/piezas/{int(id_pieza)}"
        return Ticket.desde_json(self._pedir("DELETE", ruta))

    # ---------- Resumen general ----------

    def resumen_general(self):
        return ResumenGeneral.desde_json(self._pedir("GET", "/resumen"))
