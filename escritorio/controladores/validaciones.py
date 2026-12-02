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
