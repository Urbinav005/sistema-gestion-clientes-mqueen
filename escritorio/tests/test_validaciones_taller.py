# Pruebas E-26 a E-28: revisiones rápidas de los formularios de cliente, vehículo y cita,
# con los mismos textos que la web.
from controladores.validaciones import revisar_cita, revisar_cliente, revisar_vehiculo

VEHICULO_OK = {"id_cliente": 5, "placas": "PRB-201", "marca": "Nissan", "modelo": "Versa", "anio": "2019", "kilometraje": ""}
CITA_OK = {"id_cliente": 5, "id_vehiculo": 3, "motivo": "Cambio de aceite", "costo_mano_obra": "350"}


def test_e_26_revisar_cliente():
    assert revisar_cliente({"nombre": " ", "telefono": ""}) == {
        "nombre": "El nombre es obligatorio",
        "telefono": "El teléfono es obligatorio",
    }
    assert revisar_cliente({"nombre": "PRUEBA Ramon", "telefono": "618 123 4567"}) == {}


def test_e_27_revisar_vehiculo():
    assert revisar_vehiculo({**VEHICULO_OK, "id_cliente": None}) == {"id_cliente": "Selecciona un cliente"}
    assert revisar_vehiculo({**VEHICULO_OK, "placas": "  "}) == {"placas": "Las placas son obligatorias"}
    assert revisar_vehiculo({**VEHICULO_OK, "anio": "abc"}) == {"anio": "El año debe ser un número entero"}
    assert revisar_vehiculo({**VEHICULO_OK, "kilometraje": "1.5"}) == {
        "kilometraje": "El kilometraje debe ser un número entero"
    }
    assert revisar_vehiculo(VEHICULO_OK) == {}


def test_e_28_revisar_cita():
    sin_nada = revisar_cita({"id_cliente": None, "id_vehiculo": None, "motivo": "", "costo_mano_obra": ""})
    assert sin_nada == {
        "id_cliente": "Selecciona un cliente",
        "id_vehiculo": "Selecciona un vehículo",
        "motivo": "El motivo es obligatorio",
    }
    assert revisar_cita({**CITA_OK, "costo_mano_obra": "-1"}) == {
        "costo_mano_obra": "El costo de mano de obra no puede ser negativo"
    }
    assert revisar_cita({**CITA_OK, "costo_mano_obra": "abc"}) == {
        "costo_mano_obra": "El costo de mano de obra debe ser un número"
    }
    # Costo vacío cuenta como 0: no es error
    assert revisar_cita({**CITA_OK, "costo_mano_obra": ""}) == {}
    # En la edición no se piden cliente ni vehículo
    edicion = {"id_cliente": None, "id_vehiculo": None, "motivo": "Afinacion", "costo_mano_obra": "0"}
    assert revisar_cita(edicion, es_edicion=True) == {}
