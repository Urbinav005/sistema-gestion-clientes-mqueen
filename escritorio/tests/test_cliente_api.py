# Pruebas E-01 a E-09: el cliente de la API del escritorio. Usan una función enviar falsa:
# ninguna prueba toca la red ni la base.
import json
import urllib.error
from decimal import Decimal

import pytest

from controladores import cliente_api
from controladores.cliente_api import MENSAJE_SIN_CONEXION, ClienteApi, ErrorApi
from modelos.administrador import Administrador
from modelos.pieza import Pieza

URL = "http://api-de-prueba/api"

ADMIN = {"id_admin": 1, "nombre": "Admin de prueba", "usuario": "admin"}
LOGIN_OK = {"token": "token-de-prueba", "tipo": "bearer", "expira_en_minutos": 480, "administrador": ADMIN}
PIEZA = {
    "id_pieza": 7,
    "nombre": "Bujia",
    "descripcion": None,
    "cantidad": 3,
    "stock_minimo": 6,
    "precio_unitario": "95.50",
    "stock_bajo": True,
    "estado_stock": "critico",
}


class EnviarFalso:
    """Reemplaza a enviar_http: guarda cada petición y devuelve respuestas preparadas."""

    def __init__(self, *respuestas):
        self.respuestas = list(respuestas)
        self.peticiones = []

    def __call__(self, metodo, url, cabeceras, cuerpo):
        self.peticiones.append({"metodo": metodo, "url": url, "cabeceras": cabeceras, "cuerpo": cuerpo})
        respuesta = self.respuestas.pop(0)
        if isinstance(respuesta, Exception):
            raise respuesta
        estado, datos = respuesta
        texto = datos if isinstance(datos, str) else json.dumps(datos)
        return estado, texto

    @property
    def ultima(self):
        return self.peticiones[-1]


def cliente_con(*respuestas):
    enviar = EnviarFalso(*respuestas)
    return ClienteApi(url_base=URL, enviar=enviar), enviar


def test_e_01_iniciar_sesion():
    api, enviar = cliente_con((200, LOGIN_OK))
    admin = api.iniciar_sesion("admin", "secreta-123")

    peticion = enviar.ultima
    assert peticion["metodo"] == "POST"
    assert peticion["url"] == f"{URL}/auth/login"
    assert json.loads(peticion["cuerpo"]) == {"usuario": "admin", "password": "secreta-123"}
    assert "Authorization" not in peticion["cabeceras"]
    assert api.token == "token-de-prueba"
    assert isinstance(admin, Administrador)
    assert api.administrador == admin


def test_e_02_con_sesion_manda_el_token():
    api, enviar = cliente_con((200, LOGIN_OK), (200, [PIEZA]))
    api.iniciar_sesion("admin", "secreta-123")
    piezas = api.listar_inventario()

    assert enviar.ultima["cabeceras"]["Authorization"] == "Bearer token-de-prueba"
    assert len(piezas) == 1
    assert isinstance(piezas[0], Pieza)


def test_e_03_login_incorrecto_no_vence_sesion():
    api, _ = cliente_con((401, {"detail": "Usuario o contraseña incorrectos", "errores": []}))
    llamadas = []
    api.al_vencer_sesion = llamadas.append

    with pytest.raises(ErrorApi) as error:
        api.iniciar_sesion("admin", "otra")
    assert error.value.estado == 401
    assert error.value.detalle == "Usuario o contraseña incorrectos"
    assert llamadas == []


def test_e_04_sesion_vencida():
    # RN-13
    detalle = "Tu sesión expiró o no es válida. Inicia sesión de nuevo"
    api, _ = cliente_con((200, LOGIN_OK), (401, {"detail": detalle, "errores": []}))
    llamadas = []
    api.al_vencer_sesion = llamadas.append
    api.iniciar_sesion("admin", "secreta-123")

    with pytest.raises(ErrorApi) as error:
        api.listar_inventario()
    assert error.value.estado == 401
    assert api.token is None
    assert api.administrador is None
    assert llamadas == [detalle]


def test_e_05_sin_conexion():
    # La función enviar avisa la falla de conexión igual que enviar_http
    api, _ = cliente_con(ErrorApi(0, MENSAJE_SIN_CONEXION, []))
    with pytest.raises(ErrorApi) as error:
        api.listar_inventario()
    assert error.value.estado == 0
    assert error.value.detalle == MENSAJE_SIN_CONEXION


def test_e_05b_enviar_http_convierte_la_falla_de_conexion(monkeypatch):
    # Sin red: se reemplaza urlopen por una función que falla como si el backend estuviera apagado
    def urlopen_falso(*args, **kwargs):
        raise urllib.error.URLError("conexión rechazada")

    monkeypatch.setattr(cliente_api.urllib.request, "urlopen", urlopen_falso)
    with pytest.raises(ErrorApi) as error:
        cliente_api.enviar_http("GET", f"{URL}/inventario", {}, None)
    assert error.value.estado == 0
    assert error.value.detalle == MENSAJE_SIN_CONEXION


def test_e_06_solo_parametros_con_valor():
    api, enviar = cliente_con((200, []), (200, []))
    api.listar_inventario(buscar="bujía", estado_stock="")
    primera = enviar.peticiones[0]["url"]
    api.listar_inventario(buscar="  ", estado_stock="critico")
    segunda = enviar.peticiones[1]["url"]

    assert primera == f"{URL}/inventario?buscar=buj%C3%ADa"
    assert segunda == f"{URL}/inventario?estado_stock=critico"


def test_e_07_precio_como_texto():
    api, enviar = cliente_con((201, PIEZA))
    datos = {"nombre": "Bujia", "descripcion": None, "cantidad": 3, "stock_minimo": 6, "precio_unitario": "95.50"}
    api.crear_pieza(datos)

    enviado = json.loads(enviar.ultima["cuerpo"])
    assert enviado["precio_unitario"] == "95.50"
    assert isinstance(enviado["precio_unitario"], str)
    assert enviar.ultima["cabeceras"]["Content-Type"] == "application/json"


def test_e_08_errores_del_backend():
    errores = [{"campo": "nombre", "mensaje": "El nombre es obligatorio"}]
    api, _ = cliente_con((400, {"detail": "Revisa los datos marcados", "errores": errores}), (500, "no es json"))

    with pytest.raises(ErrorApi) as error:
        api.crear_pieza({})
    assert error.value.estado == 400
    assert error.value.errores == errores

    with pytest.raises(ErrorApi) as error:
        api.listar_inventario()
    assert error.value.detalle == "Ocurrió un error inesperado"
    assert error.value.errores == []


def test_e_09_eliminar_con_204():
    api, enviar = cliente_con((204, ""))
    assert api.eliminar_pieza(7) is None
    assert enviar.ultima["metodo"] == "DELETE"
    assert enviar.ultima["url"] == f"{URL}/inventario/7"


def test_e_02b_pieza_con_decimal():
    api, _ = cliente_con((200, [PIEZA]))
    pieza = api.listar_inventario()[0]
    assert pieza.precio_unitario == Decimal("95.50")
