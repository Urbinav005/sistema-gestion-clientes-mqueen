# Cliente de la API para el escritorio: hace las peticiones HTTP, guarda la sesión en memoria
# y convierte los errores en ErrorApi. Usa las mismas rutas que frontend/src/api.js.
import json
import urllib.error
import urllib.parse
import urllib.request

from configuracion import URL_API
from modelos.administrador import Administrador
from modelos.pieza import Pieza, ResumenInventario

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
            # Solo los parámetros que traen algo
            con_valor = {
                nombre: valor
                for nombre, valor in parametros.items()
                if valor is not None and str(valor).strip() != ""
            }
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
