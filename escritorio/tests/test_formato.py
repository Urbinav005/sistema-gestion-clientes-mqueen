# Pruebas E-12 y E-13: formato del dinero y niveles de stock (RN-16) iguales a los del backend.
from decimal import Decimal

from modelos.pieza import Pieza
from vistas.formato import formato_dinero


def test_e_12_formato_dinero():
    assert formato_dinero(Decimal("85905.00")) == "$85,905.00"
    assert formato_dinero("0.50") == "$0.50"


def test_e_13_niveles_como_el_backend():
    # RN-16: los mismos casos de P5-01, P5-02 y P5-03
    casos = [
        (0, 6, "critico"), (3, 6, "critico"), (4, 6, "bajo"), (6, 6, "bajo"), (7, 6, "suficiente"),
        (2, 5, "critico"), (3, 5, "bajo"), (5, 5, "bajo"), (6, 5, "suficiente"),
        (0, 0, "critico"), (1, 0, "suficiente"), (1, 1, "bajo"),
    ]
    for cantidad, minimo, esperado in casos:
        assert Pieza.calcular_estado_stock(cantidad, minimo) == esperado, (cantidad, minimo)
