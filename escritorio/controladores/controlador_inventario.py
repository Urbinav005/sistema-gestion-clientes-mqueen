# CONTROLADOR · Inventario: lista, resumen, alta y edición de refacciones, eliminación
# y el aviso de nivel de stock del formulario (RN-16, calculado por el Modelo).
from decimal import Decimal

from controladores.controlador_base import ControladorBase
from controladores.validaciones import revisar_refaccion
from modelos.pieza import Pieza

LARGO_DESCRIPCION = 255


# HERENCIA: ControladorInventario hereda de ControladorBase
class ControladorInventario(ControladorBase):
    def listar(self, buscar=None, estado_stock=None):
        return self.ejecutar(self._acceso_datos.listar_inventario, buscar, estado_stock)

    def resumen(self):
        return self.ejecutar(self._acceso_datos.resumen_inventario)

    def guardar_pieza(self, campos, id_pieza=None):
        """campos: los textos del formulario. Valida, crea la Pieza y la manda a la API."""
        errores = revisar_refaccion(campos)
        if errores:
            return self.error_de_formulario(errores)

        def accion():
            descripcion = campos.get("descripcion", "").strip()[:LARGO_DESCRIPCION]
            # Los setters de Pieza vuelven a revisar RN-03 y RN-04
            pieza = Pieza(
                id_pieza,
                campos["nombre"],
                descripcion or None,
                int(campos["cantidad"].strip()),
                int(campos["stock_minimo"].strip()),
                Decimal(campos["precio_unitario"].strip()),
            )
            if id_pieza is None:
                return self._acceso_datos.crear_pieza(pieza.a_diccionario())
            return self._acceso_datos.actualizar_pieza(id_pieza, pieza.a_diccionario())

        return self.ejecutar(accion, mensaje_exito="Refacción guardada")

    def eliminar_pieza(self, pieza):
        return self.ejecutar(self._acceso_datos.eliminar_pieza, pieza.id_pieza, mensaje_exito="Refacción eliminada")

    def confirmacion_eliminar(self, pieza):
        return f'¿Eliminar "{self.texto_de(pieza)}"? Esta acción no se puede deshacer.'

    def nivel_de_stock(self, texto_cantidad, texto_minimo):
        """El nivel con el que quedaría la pieza, o None si los textos no son enteros >= 0."""
        cantidad = texto_cantidad.strip()
        minimo = texto_minimo.strip()
        if not cantidad.isdecimal() or not minimo.isdecimal():
            return None
        # RN-16: la fórmula vive en el Modelo
        return Pieza.calcular_estado_stock(int(cantidad), int(minimo))
