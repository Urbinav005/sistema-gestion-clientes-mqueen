# Pruebas E-23 a E-25: modelos de citas, vehículos y clientes, y las funciones de fecha.
# Las fechas se leen en hora local y sin zona, igual que en la web.
from datetime import date, datetime
from decimal import Decimal

from modelos.cita import Cita
from modelos.cliente import Cliente
from modelos.vehiculo import Vehiculo
from controladores.fechas import fecha_hora_para_api
from vistas.formato import formato_fecha, formato_hora, lunes_de

CLIENTE_CORTO = {"id_cliente": 5, "nombre": "PRUEBA Ramon", "telefono": "6181234567", "activo": False}
VEHICULO = {
    "id_vehiculo": 3, "id_cliente": 5, "placas": "PRB-201", "marca": "Nissan", "modelo": "Versa",
    "anio": None, "kilometraje": 50000, "activo": True, "cliente": CLIENTE_CORTO, "ultima_visita": None,
}


def test_e_23_cita_con_fecha_local():
    datos = {
        "id_cita": 9, "id_vehiculo": 3, "fecha": "2026-12-05T19:30:00", "motivo": "Afinacion",
        "estado": "Pendiente", "costo_mano_obra": None, "total": "0.00",
        "vehiculo": {k: VEHICULO[k] for k in ("id_vehiculo", "placas", "marca", "modelo", "anio", "cliente")},
    }
    cita = Cita.desde_json(datos)
    assert cita.fecha.hour == 19
    assert cita.fecha.tzinfo is None
    assert cita.costo_mano_obra is None
    assert isinstance(cita.total, Decimal)


def test_e_24_vehiculo_y_cliente():
    sin_visita = Vehiculo.desde_json(VEHICULO)
    con_visita = Vehiculo.desde_json({**VEHICULO, "ultima_visita": "2026-11-20T10:00:00"})
    assert sin_visita.ultima_visita is None
    assert con_visita.ultima_visita == datetime(2026, 11, 20, 10, 0)
    assert sin_visita.cliente.activo is False

    cliente = Cliente.desde_json({
        "id_cliente": 5, "nombre": "PRUEBA Ramon", "telefono": "6181234567", "correo": None,
        "creado_en": "2026-12-01T10:00:00", "activo": True, "total_vehiculos": 2,
    })
    assert cliente.total_vehiculos == 2
    assert isinstance(cliente.total_vehiculos, int)
    assert cliente.activo is True


def test_e_25_funciones_de_fecha():
    momento = datetime(2026, 12, 5, 19, 30)
    assert formato_fecha(momento) == "5 dic 2026"
    assert formato_hora(momento) == "19:30"
    assert fecha_hora_para_api("2026-12-05", "07:05") == "2026-12-05T07:05:00"
    # 2026-12-06 es domingo y 2026-11-30 es lunes
    assert lunes_de(date(2026, 12, 6)) == date(2026, 11, 30)
    assert lunes_de(date(2026, 11, 30)) == date(2026, 11, 30)
