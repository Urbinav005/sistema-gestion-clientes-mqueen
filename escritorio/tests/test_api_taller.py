# Pruebas E-15 a E-22: métodos de clientes, vehículos, citas y resumen del cliente de la API.
# Usan una función enviar falsa: ninguna prueba toca la red ni la base.
import json
from decimal import Decimal

from modelos.acceso_datos import ClienteApi
from modelos.cita import Cita, Ticket
from modelos.cliente import Cliente
from modelos.pieza import Pieza
from modelos.resumen import ResumenGeneral
from controladores.fechas import fecha_hora_para_api

URL = "http://api-de-prueba/api"

CLIENTE_CORTO = {"id_cliente": 5, "nombre": "PRUEBA Ramon", "telefono": "6181234567", "activo": True}
CLIENTE = {**CLIENTE_CORTO, "correo": None, "creado_en": "2026-12-01T10:00:00", "total_vehiculos": 1}
VEHICULO_CORTO = {"id_vehiculo": 3, "placas": "PRB-201", "marca": "Nissan", "modelo": "Versa", "anio": 2019, "cliente": CLIENTE_CORTO}
CITA = {
    "id_cita": 9, "id_vehiculo": 3, "fecha": "2026-12-05T19:30:00", "motivo": "Cambio de aceite",
    "estado": "Pendiente", "costo_mano_obra": "350.00", "vehiculo": VEHICULO_CORTO, "total": "350.00",
}
RENGLON = {"id_pieza": 4, "nombre": "Bujia", "cantidad": 1, "precio_unitario": "95.50", "importe": "95.50"}
TICKET = {
    "id_cita": 9, "fecha": "2026-12-05T19:30:00", "motivo": "Cambio de aceite", "estado": "Pendiente",
    "vehiculo": VEHICULO_CORTO, "renglones": [RENGLON], "costo_mano_obra": "350.00",
    "subtotal_piezas": "95.50", "total": "445.50", "aviso": None,
}
PIEZA = {
    "id_pieza": 4, "nombre": "Bujia", "descripcion": None, "cantidad": 1, "stock_minimo": 6,
    "precio_unitario": "95.50", "stock_bajo": True, "estado_stock": "critico",
}


class EnviarFalso:
    """Reemplaza a enviar_http: guarda cada petición y devuelve respuestas preparadas."""

    def __init__(self, *respuestas):
        self.respuestas = list(respuestas)
        self.peticiones = []

    def __call__(self, metodo, url, cabeceras, cuerpo):
        self.peticiones.append({"metodo": metodo, "url": url, "cabeceras": cabeceras, "cuerpo": cuerpo})
        estado, datos = self.respuestas.pop(0)
        return estado, datos if isinstance(datos, str) else json.dumps(datos)

    @property
    def ultima(self):
        return self.peticiones[-1]


def cliente_con(*respuestas):
    enviar = EnviarFalso(*respuestas)
    return ClienteApi(url_base=URL, enviar=enviar), enviar


def test_e_15_booleanos_como_la_web():
    api, enviar = cliente_con((200, [CLIENTE]), (200, []))
    clientes = api.listar_clientes(incluir_inactivos=True)
    api.listar_clientes()

    assert enviar.peticiones[0]["url"] == f"{URL}/clientes?incluir_inactivos=true"
    assert enviar.peticiones[1]["url"] == f"{URL}/clientes"
    assert isinstance(clientes[0], Cliente)


def test_e_16_vehiculos_solo_con_id_cliente():
    api, enviar = cliente_con((200, []))
    api.listar_vehiculos(buscar="", id_cliente=3)
    assert enviar.ultima["url"] == f"{URL}/vehiculos?id_cliente=3"


def test_e_17_baja_y_reactivar_cliente():
    api, enviar = cliente_con((204, ""), (200, CLIENTE))
    assert api.dar_de_baja_cliente(5) is None
    assert enviar.peticiones[0]["metodo"] == "DELETE"
    assert enviar.peticiones[0]["url"] == f"{URL}/clientes/5"

    reactivado = api.reactivar_cliente(5)
    assert enviar.ultima["metodo"] == "POST"
    assert enviar.ultima["url"] == f"{URL}/clientes/5/reactivar"
    assert isinstance(reactivado, Cliente)


def test_e_18_cita_con_fecha_local_y_costo_texto():
    api, enviar = cliente_con((201, CITA))
    datos = {
        "id_vehiculo": 3,
        "fecha": fecha_hora_para_api("2026-12-05", "19:30"),
        "motivo": "Cambio de aceite",
        "costo_mano_obra": "350",
    }
    api.crear_cita(datos)

    enviado = json.loads(enviar.ultima["cuerpo"])
    # Hora local sin zona: ni "Z" ni "+00:00"
    assert enviado["fecha"] == "2026-12-05T19:30:00"
    assert enviado["costo_mano_obra"] == "350"
    assert isinstance(enviado["costo_mano_obra"], str)


def test_e_19_cambiar_estado():
    # RN-06
    api, enviar = cliente_con((200, {**CITA, "estado": "En proceso"}))
    cita = api.cambiar_estado_cita(9, "En proceso")
    assert enviar.ultima["metodo"] == "PUT"
    assert enviar.ultima["url"] == f"{URL}/citas/9/estado"
    assert json.loads(enviar.ultima["cuerpo"]) == {"estado": "En proceso"}
    assert cita.estado == "En proceso"


def test_e_20_agregar_pieza_con_aviso():
    # RN-02, RN-08
    aviso = "Stock bajo: quedan 1 de Bujia"
    api, enviar = cliente_con((201, {**TICKET, "aviso": aviso}))
    ticket = api.agregar_pieza_cita(9, 4, 1)

    assert enviar.ultima["url"] == f"{URL}/citas/9/piezas"
    assert json.loads(enviar.ultima["cuerpo"]) == {"id_pieza": 4, "cantidad": 1}
    assert isinstance(ticket, Ticket)
    assert ticket.renglones[0].precio_unitario == Decimal("95.50")
    assert isinstance(ticket.total, Decimal)
    assert ticket.aviso == aviso


def test_e_21_quitar_pieza():
    api, enviar = cliente_con((200, {**TICKET, "renglones": [], "subtotal_piezas": "0.00", "total": "350.00"}))
    ticket = api.quitar_pieza_cita(9, 4)
    assert enviar.ultima["metodo"] == "DELETE"
    assert enviar.ultima["url"] == f"{URL}/citas/9/piezas/4"
    assert isinstance(ticket, Ticket)
    assert ticket.renglones == []


def test_e_22_resumen_general():
    datos = {
        "fecha": "2026-12-05", "vehiculos_en_taller": 2, "citas_hoy": 3, "citas_hoy_pendientes": 1,
        "clientes_registrados": 9, "clientes_nuevos_mes": 1, "stock_bajo": 11, "stock_critico": 4,
        "proximas_citas": [CITA], "alertas_inventario": [PIEZA],
    }
    api, enviar = cliente_con((200, datos))
    resumen = api.resumen_general()

    assert enviar.ultima["url"] == f"{URL}/resumen"
    assert isinstance(resumen, ResumenGeneral)
    assert isinstance(resumen.proximas_citas[0], Cita)
    assert isinstance(resumen.alertas_inventario[0], Pieza)
    assert resumen.stock_critico == 4
