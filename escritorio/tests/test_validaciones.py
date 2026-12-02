# Prueba E-14: revisiones rápidas del formulario de refacción, con los mismos textos que la web.
from controladores.validaciones import revisar_refaccion

CORRECTO = {"nombre": "Bujia", "cantidad": "12", "stock_minimo": "6", "precio_unitario": "95.50"}


def con(**cambios):
    datos = dict(CORRECTO)
    datos.update(cambios)
    return datos


def test_e_14_revisar_refaccion():
    vacio = revisar_refaccion({"nombre": "", "cantidad": "", "stock_minimo": "", "precio_unitario": ""})
    assert vacio == {
        "nombre": "El nombre es obligatorio",
        "cantidad": "La cantidad debe ser un número entero",
        "stock_minimo": "El stock mínimo debe ser un número entero",
        "precio_unitario": "El precio debe ser un número",
    }

    assert revisar_refaccion(con(cantidad="-1")) == {"cantidad": "La cantidad no puede ser negativa"}
    assert revisar_refaccion(con(cantidad="2.5")) == {"cantidad": "La cantidad debe ser un número entero"}
    assert revisar_refaccion(con(precio_unitario="0")) == {"precio_unitario": "El precio debe ser mayor a 0"}
    assert revisar_refaccion(con(precio_unitario="abc")) == {"precio_unitario": "El precio debe ser un número"}
    assert revisar_refaccion(con(stock_minimo="-3")) == {"stock_minimo": "El stock mínimo no puede ser negativo"}
    assert revisar_refaccion(CORRECTO) == {}
