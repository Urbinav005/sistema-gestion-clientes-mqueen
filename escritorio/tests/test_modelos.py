# Pruebas E-10 y E-11: los modelos convierten el JSON de la API con los tipos correctos
# (el dinero como Decimal, nunca como float).
from decimal import Decimal

from modelos.pieza import Pieza, ResumenInventario


def test_e_10_pieza_desde_json():
    # Un JSON como el que manda GET /api/inventario
    datos = {
        "id_pieza": 4,
        "nombre": "Filtro de aceite",
        "descripcion": "Para motor 1.6",
        "cantidad": 15,
        "stock_minimo": 8,
        "precio_unitario": "95.50",
        "stock_bajo": False,
        "estado_stock": "suficiente",
    }
    pieza = Pieza.desde_json(datos)
    assert pieza.precio_unitario == Decimal("95.50")
    assert isinstance(pieza.precio_unitario, Decimal)
    assert pieza.estado_stock == "suficiente"
    assert pieza.descripcion == "Para motor 1.6"
    assert pieza.cantidad == 15


def test_e_11_resumen_desde_json():
    datos = {
        "total_piezas": 36,
        "stock_bajo": 11,
        "valor_inventario": "85905.00",
        "suficiente": 25,
        "bajo": 7,
        "critico": 4,
    }
    resumen = ResumenInventario.desde_json(datos)
    assert (resumen.total_piezas, resumen.suficiente, resumen.bajo, resumen.critico) == (36, 25, 7, 4)
    assert all(isinstance(n, int) for n in (resumen.total_piezas, resumen.suficiente, resumen.bajo, resumen.critico))
    assert resumen.valor_inventario == Decimal("85905.00")
    assert isinstance(resumen.valor_inventario, Decimal)
