# Pruebas E-29 a E-40: encapsulamiento, herencia y polimorfismo de los modelos, y los controladores
# (ControladorBase.ejecutar, guardar sin tocar el acceso a datos y el orden de la agenda). Sin red ni ventanas.
from datetime import date, datetime, timedelta, timezone
from decimal import Decimal

import pytest

from controladores.controlador_base import ControladorBase
from controladores.controlador_citas import ControladorCitas
from controladores.controlador_inventario import ControladorInventario
from modelos.acceso_datos import ErrorApi
from modelos.cita import ESTADOS_CITA, Cita
from modelos.cliente import Cliente, ClienteCorto
from modelos.entidad import Entidad
from modelos.pieza import Pieza
from modelos.vehiculo import Vehiculo

FECHA = datetime(2026, 12, 5, 19, 30)


def pieza_valida(**cambios):
    datos = {"id_pieza": 4, "nombre": "Filtro de aceite", "descripcion": None, "cantidad": 12,
             "stock_minimo": 4, "precio_unitario": Decimal("95.50")}
    datos.update(cambios)
    return Pieza(**datos)


def cliente_corto():
    return ClienteCorto(5, "Ramon Perez", "618 123 4567")


# ---------- Encapsulamiento (setters que validan) ----------

def test_e_29_pieza_rechaza_valores_invalidos():
    # RN-04 y RN-03
    with pytest.raises(ValueError, match="La cantidad no puede ser negativa"):
        pieza_valida(cantidad=-1)
    with pytest.raises(ValueError, match="El stock mínimo no puede ser negativo"):
        pieza_valida(stock_minimo=-1)
    with pytest.raises(ValueError, match="El precio debe ser mayor a 0"):
        pieza_valida(precio_unitario=Decimal("0"))
    # También al cambiar un valor de una pieza que ya existe
    pieza = pieza_valida()
    with pytest.raises(ValueError):
        pieza.cantidad = -5
    assert pieza.cantidad == 12


def test_e_30_cita_valida_estado_y_fecha():
    # RN-06
    with pytest.raises(ValueError, match="Estado de cita no válido"):
        Cita(1, 3, FECHA, "Aceite", "Lista")
    with pytest.raises(ValueError, match="La fecha debe estar en hora local"):
        Cita(1, 3, FECHA.replace(tzinfo=timezone(timedelta(hours=-6))), "Aceite")
    for estado in ESTADOS_CITA:
        assert Cita(1, 3, FECHA, "Aceite", estado).estado == estado


def test_e_31_cliente_y_vehiculo_validan():
    with pytest.raises(ValueError, match="El nombre es obligatorio"):
        Cliente(5, "  ", "618 123 4567", None)
    with pytest.raises(ValueError, match="Las placas son obligatorias"):
        Vehiculo(3, "", "Nissan", "Versa", 2018, cliente_corto(), 5)
    with pytest.raises(ValueError, match="El año debe estar entre 1950 y 2100"):
        Vehiculo(3, "ABC-123", "Nissan", "Versa", 1800, cliente_corto(), 5)


def test_e_32_los_ids_no_se_pueden_cambiar():
    pieza = pieza_valida()
    with pytest.raises(AttributeError):
        pieza.id_pieza = 5
    with pytest.raises(AttributeError):
        pieza.id = 5
    assert pieza.id_pieza == 4


def test_e_33_atributo_privado_no_se_ve_desde_fuera():
    pieza = pieza_valida()
    with pytest.raises(AttributeError):
        pieza.__cantidad  # noqa: B018 (se prueba que el atributo privado no es accesible)
    # El valor solo se lee por su getter
    assert pieza.cantidad == 12


# ---------- Herencia y polimorfismo ----------

def test_e_34_polimorfismo_con_entidad():
    cc = cliente_corto()
    entidades = [
        pieza_valida(),
        Cliente(5, "Ramon Perez", "618 123 4567", None, True, 2),
        Vehiculo(3, "ABC-123", "Nissan", "Versa", 2018, cc, 5),
        Cita(12, 3, FECHA, "Aceite"),
    ]
    esperados = [
        "Filtro de aceite (12 piezas)",
        "Ramon Perez (2 vehículos)",
        "ABC-123 · Nissan Versa 2018 (de Ramon Perez)",
        "Cita #12 · 5 dic 2026 19:30 · Pendiente",
    ]
    for entidad, texto in zip(entidades, esperados):
        # HERENCIA: todas son Entidad; POLIMORFISMO: cada una se describe a su manera
        assert isinstance(entidad, Entidad)
        assert entidad.describir() == texto
        assert str(entidad) == texto
    with pytest.raises(TypeError):
        Entidad(1)


def test_e_35_a_diccionario_para_la_api():
    pieza = pieza_valida(descripcion="Para motor 1.6")
    assert pieza.a_diccionario() == {
        "nombre": "Filtro de aceite",
        "descripcion": "Para motor 1.6",
        "cantidad": 12,
        "stock_minimo": 4,
        "precio_unitario": "95.50",
    }
    cita = Cita(None, 3, FECHA, "Cambio de aceite", "Pendiente", Decimal("350.00"))
    assert cita.a_diccionario() == {
        "fecha": "2026-12-05T19:30:00",
        "motivo": "Cambio de aceite",
        "costo_mano_obra": "350.00",
        "id_vehiculo": 3,
    }


# ---------- ControladorBase.ejecutar ----------

def falla_con(error):
    def accion(*_):
        raise error
    return accion


def test_e_36_ejecutar_con_exito():
    controlador = ControladorBase(acceso_datos=None)
    resultado = controlador.ejecutar(lambda a, b: a + b, 2, 3, mensaje_exito="Listo")
    assert resultado.exito is True
    assert resultado.dato == 5
    assert resultado.mensaje == "Listo"


def test_e_37_ejecutar_con_error_de_la_api():
    controlador = ControladorBase(acceso_datos=None)
    errores = [{"campo": "nombre", "mensaje": "Ya existe una pieza con ese nombre"}]
    resultado = controlador.ejecutar(falla_con(ErrorApi(409, "Ya existe una pieza con ese nombre", errores)))
    assert resultado.exito is False
    assert resultado.errores == {"nombre": "Ya existe una pieza con ese nombre"}
    assert resultado.sesion_vencida is False

    # RN-13: un 401 marca la sesión vencida y no muestra mensaje
    vencida = controlador.ejecutar(falla_con(ErrorApi(401, "Tu sesión expiró")))
    assert vencida.exito is False
    assert vencida.sesion_vencida is True
    assert vencida.mensaje == ""


def test_e_38_ejecutar_no_lanza_errores():
    controlador = ControladorBase(acceso_datos=None)
    por_setter = controlador.ejecutar(falla_con(ValueError("La cantidad no puede ser negativa")))
    assert por_setter.exito is False
    assert por_setter.mensaje == "La cantidad no puede ser negativa"

    inesperado = controlador.ejecutar(falla_con(RuntimeError("algo raro")))
    assert inesperado.exito is False
    assert inesperado.mensaje == "Ocurrió un error inesperado"


# ---------- Controladores de inventario y citas ----------

class AccesoQueFalla:
    """Acceso a datos falso: si alguien lo llama, la prueba falla."""

    def __getattr__(self, nombre):
        raise AssertionError(f"No se debía llamar al acceso a datos ({nombre})")


def test_e_39_guardar_pieza_invalida_no_llama_al_modelo():
    controlador = ControladorInventario(AccesoQueFalla())
    campos = {"nombre": "Bujia", "descripcion": "", "cantidad": "abc", "stock_minimo": "6", "precio_unitario": "95.50"}
    resultado = controlador.guardar_pieza(campos)
    assert resultado.exito is False
    assert resultado.errores == {"cantidad": "La cantidad debe ser un número entero"}


class AccesoConCitasDesordenadas:
    def __init__(self):
        self.pedido = None

    def listar_citas(self, fecha, estado):
        self.pedido = (fecha, estado)
        return [Cita(i, 3, datetime(2026, 12, 5, hora), "Servicio") for i, hora in ((1, 19), (2, 9), (3, 13))]


def test_e_40_agenda_ordenada_por_hora():
    acceso = AccesoConCitasDesordenadas()
    resultado = ControladorCitas(acceso).listar_del_dia(date(2026, 12, 5), "Pendiente")
    assert resultado.exito is True
    assert [cita.fecha.hour for cita in resultado.dato] == [9, 13, 19]
    # El día se manda a la API como texto, sin zona
    assert acceso.pedido == ("2026-12-05", "Pendiente")
