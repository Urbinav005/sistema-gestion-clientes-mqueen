# Revisiones rápidas del formulario de refacción, con los mismos textos que la web.
# Solo ahorran un viaje: quien valida de verdad es el backend.
import re
from decimal import Decimal, InvalidOperation

ENTERO = re.compile(r"^-?\d+$")


def _revisar_entero(texto, mensaje_entero, mensaje_negativo):
    """Devuelve el mensaje de error del campo entero, o '' si está bien."""
    limpio = texto.strip()
    if not ENTERO.match(limpio):
        return mensaje_entero
    if int(limpio) < 0:
        return mensaje_negativo
    return ""


def revisar_refaccion(campos):
    """Recibe los textos del formulario y devuelve {campo: mensaje}; vacío si todo está bien."""
    errores = {}

    if campos.get("nombre", "").strip() == "":
        errores["nombre"] = "El nombre es obligatorio"

    # RN-01, RN-04: la cantidad no puede ser negativa
    cantidad = _revisar_entero(
        campos.get("cantidad", ""),
        "La cantidad debe ser un número entero",
        "La cantidad no puede ser negativa",
    )
    if cantidad:
        errores["cantidad"] = cantidad

    # RN-04: el stock mínimo no puede ser negativo
    minimo = _revisar_entero(
        campos.get("stock_minimo", ""),
        "El stock mínimo debe ser un número entero",
        "El stock mínimo no puede ser negativo",
    )
    if minimo:
        errores["stock_minimo"] = minimo

    # RN-03: el precio debe ser mayor a 0. Decimal, nunca float.
    texto_precio = campos.get("precio_unitario", "").strip()
    try:
        precio = Decimal(texto_precio)
        if not precio.is_finite():
            raise InvalidOperation
    except InvalidOperation:
        errores["precio_unitario"] = "El precio debe ser un número"
    else:
        if precio <= 0:
            errores["precio_unitario"] = "El precio debe ser mayor a 0"

    return errores


def revisar_cliente(campos):
    """Nombre y teléfono obligatorios. El formato lo revisa el backend."""
    errores = {}
    if campos.get("nombre", "").strip() == "":
        errores["nombre"] = "El nombre es obligatorio"
    if campos.get("telefono", "").strip() == "":
        errores["telefono"] = "El teléfono es obligatorio"
    return errores


def revisar_vehiculo(campos):
    """Cliente, placas, marca y modelo obligatorios; año y kilometraje opcionales pero enteros."""
    errores = {}
    # RN-12: todo vehículo pertenece a un cliente
    if campos.get("id_cliente") is None:
        errores["id_cliente"] = "Selecciona un cliente"
    if campos.get("placas", "").strip() == "":
        errores["placas"] = "Las placas son obligatorias"
    if campos.get("marca", "").strip() == "":
        errores["marca"] = "La marca es obligatoria"
    if campos.get("modelo", "").strip() == "":
        errores["modelo"] = "El modelo es obligatorio"
    anio = campos.get("anio", "").strip()
    if anio != "" and not ENTERO.match(anio):
        errores["anio"] = "El año debe ser un número entero"
    kilometraje = campos.get("kilometraje", "").strip()
    if kilometraje != "" and not ENTERO.match(kilometraje):
        errores["kilometraje"] = "El kilometraje debe ser un número entero"
    return errores


def revisar_cita(campos, es_edicion=False):
    """Al agendar se piden cliente y vehículo; motivo obligatorio; costo vacío cuenta como 0."""
    errores = {}
    # RN-12: toda cita pertenece a un vehículo de un cliente
    if not es_edicion:
        if campos.get("id_cliente") is None:
            errores["id_cliente"] = "Selecciona un cliente"
        if campos.get("id_vehiculo") is None:
            errores["id_vehiculo"] = "Selecciona un vehículo"
    if campos.get("motivo", "").strip() == "":
        errores["motivo"] = "El motivo es obligatorio"
    costo = campos.get("costo_mano_obra", "").strip()
    if costo != "":
        try:
            valor = Decimal(costo)
            if not valor.is_finite():
                raise InvalidOperation
        except InvalidOperation:
            errores["costo_mano_obra"] = "El costo de mano de obra debe ser un número"
        else:
            if valor < 0:
                errores["costo_mano_obra"] = "El costo de mano de obra no puede ser negativo"
    return errores
