-- =====================================================================
-- Consultas de la base de datos de Mqueen (Taller Auto Green)
-- =====================================================================
-- Qué es: consultas de ejemplo sobre las 6 tablas del esquema "BD", con la
-- explicación de cada una, y la vista "BD".v_stock_bajo. Parten de las consultas
-- que el equipo escribió y probó en DBeaver.
--
-- Todas son de LECTURA (SELECT), salvo el CREATE VIEW de la sección 4, que crea
-- una vista y no modifica ninguna tabla. La vista se crea UNA sola vez: si ya
-- existe, esa sentencia marca error y las demás siguen funcionando.
--
-- Cómo se usa: abrir el archivo en DBeaver (o pgAdmin) conectado a la base del
-- proyecto y ejecutar cada consulta por separado (Ctrl + Enter sobre ella).
-- Los valores de ejemplo (placas, id de cita) se pueden cambiar por otros que
-- existan en la base.
--
-- Reglas de negocio citadas: docs/database.md, sección 5.
-- =====================================================================

SET search_path TO "BD";


-- =====================================================================
-- 1. Inventario
-- =====================================================================

-- 1.1 Todo el inventario, ordenado por nombre.
SELECT id_pieza, nombre, cantidad, stock_minimo, precio_unitario
FROM inventario
ORDER BY nombre;


-- 1.2 Refacciones con stock bajo (RN-02) y cuántas faltan para el mínimo.
SELECT nombre, cantidad, stock_minimo, stock_minimo - cantidad AS faltan
FROM inventario
WHERE cantidad <= stock_minimo
ORDER BY faltan DESC;


-- 1.3 Buscar una refacción por nombre. ILIKE no distingue mayúsculas.
-- Los nombres se guardan sin acentos: se busca "bujia", no "bujía".
SELECT nombre, cantidad, precio_unitario
FROM inventario
WHERE nombre ILIKE '%filtro%';


-- 1.4 Valor total del inventario (RN-05): suma de cantidad × precio.
SELECT SUM(cantidad * precio_unitario) AS valor_inventario
FROM inventario;


-- 1.5 SUBCONSULTA: refacciones con precio mayor al promedio del inventario.
-- La consulta de adentro calcula el promedio; la de afuera compara cada pieza.
SELECT nombre, precio_unitario
FROM inventario
WHERE precio_unitario > (SELECT AVG(precio_unitario) FROM inventario)
ORDER BY precio_unitario DESC;


-- =====================================================================
-- 2. Clientes y vehículos
-- =====================================================================

-- 2.1 Clientes activos y cuántos vehículos tiene cada uno.
-- LEFT JOIN para que también salgan los clientes sin vehículos.
SELECT c.nombre, c.telefono, COUNT(v.id_vehiculo) AS vehiculos
FROM clientes c
LEFT JOIN vehiculos v ON v.id_cliente = c.id_cliente AND v.activo
WHERE c.activo
GROUP BY c.id_cliente, c.nombre, c.telefono
ORDER BY c.nombre;


-- 2.2 GROUP BY ... HAVING: clientes con 2 vehículos o más.
-- WHERE filtra filas antes de agrupar; HAVING filtra los grupos ya contados.
SELECT c.nombre, COUNT(v.id_vehiculo) AS vehiculos
FROM clientes c
JOIN vehiculos v ON v.id_cliente = c.id_cliente
WHERE c.activo AND v.activo
GROUP BY c.id_cliente, c.nombre
HAVING COUNT(v.id_vehiculo) >= 2
ORDER BY vehiculos DESC, c.nombre;


-- 2.3 Vehículos con el nombre de su dueño (RN-12: todo vehículo tiene cliente).
SELECT v.placas, v.marca, v.modelo, v.anio, c.nombre AS propietario
FROM vehiculos v
JOIN clientes c ON c.id_cliente = v.id_cliente
WHERE v.activo
ORDER BY v.marca, v.modelo;


-- 2.4 SUBCONSULTA con NOT EXISTS: clientes activos que nunca han tenido una cita.
SELECT c.nombre, c.telefono
FROM clientes c
WHERE c.activo
  AND NOT EXISTS (
      SELECT 1
      FROM vehiculos v
      JOIN citas ci ON ci.id_vehiculo = v.id_vehiculo
      WHERE v.id_cliente = c.id_cliente
  )
ORDER BY c.nombre;


-- =====================================================================
-- 3. Citas
-- =====================================================================

-- 3.1 JOIN DE 3 TABLAS: citas de hoy.
-- Junta citas, vehiculos y clientes para saber quién viene, en qué carro
-- y para qué servicio.
SELECT ci.fecha, cl.nombre AS cliente, v.placas, v.marca, v.modelo,
       ci.motivo, ci.estado
FROM citas ci
JOIN vehiculos v ON v.id_vehiculo = ci.id_vehiculo
JOIN clientes cl ON cl.id_cliente = v.id_cliente
WHERE ci.fecha::date = CURRENT_DATE
ORDER BY ci.fecha;


-- 3.2 Historial de servicios de un vehículo, buscado por sus placas.
SELECT ci.fecha, ci.motivo, ci.estado, ci.costo_mano_obra
FROM citas ci
JOIN vehiculos v ON v.id_vehiculo = ci.id_vehiculo
WHERE v.placas = 'DUR-321-D'
ORDER BY ci.fecha DESC;


-- 3.3 Refacciones usadas en una cita (el detalle del ticket).
-- RN-08: se usa el precio guardado en citas_inventario, que es el que tenía
-- la pieza el día que se agregó, no el precio actual del inventario.
SELECT i.nombre, cu.cantidad, cu.precio_unitario,
       cu.cantidad * cu.precio_unitario AS importe
FROM citas_inventario cu
JOIN inventario i ON i.id_pieza = cu.id_pieza
WHERE cu.id_cita = 3;


-- 3.4 Total a cobrar por cada cita.
-- RN-09: total = mano de obra + refacciones. COALESCE pone 0 si no usó refacciones.
-- RN-10: una cita Cancelada no cobra nada, aunque conserve sus renglones.
SELECT ci.id_cita, ci.motivo, ci.estado, ci.costo_mano_obra,
       COALESCE(SUM(cu.cantidad * cu.precio_unitario), 0) AS refacciones,
       CASE
           WHEN ci.estado = 'Cancelada' THEN 0
           ELSE COALESCE(ci.costo_mano_obra, 0)
                + COALESCE(SUM(cu.cantidad * cu.precio_unitario), 0)
       END AS total
FROM citas ci
LEFT JOIN citas_inventario cu ON cu.id_cita = ci.id_cita
GROUP BY ci.id_cita, ci.motivo, ci.estado, ci.costo_mano_obra
ORDER BY ci.id_cita;


-- 3.5 Citas por estado (RN-06: Pendiente, En proceso, Terminada o Cancelada).
SELECT estado, COUNT(*) AS citas
FROM citas
GROUP BY estado
ORDER BY citas DESC;


-- 3.6 GROUP BY ... HAVING: refacciones más usadas (2 unidades o más).
-- RN-10: no se cuentan las citas Canceladas, porque sus piezas regresaron al stock.
SELECT i.nombre, SUM(cu.cantidad) AS unidades_usadas
FROM citas_inventario cu
JOIN inventario i ON i.id_pieza = cu.id_pieza
JOIN citas ci ON ci.id_cita = cu.id_cita
WHERE ci.estado <> 'Cancelada'
GROUP BY i.id_pieza, i.nombre
HAVING SUM(cu.cantidad) >= 2
ORDER BY unidades_usadas DESC, i.nombre;


-- =====================================================================
-- 4. Vista de stock bajo
-- =====================================================================

-- 4.1 La vista "BD".v_stock_bajo guarda la consulta de las piezas que necesitan
-- reabastecerse, con su nivel (RN-02 y RN-16). Una vista no guarda datos:
-- cada vez que se consulta, se calcula con el inventario de ese momento.
-- RN-16: Crítico si está agotada o tiene la mitad del mínimo o menos;
--        Stock bajo si no es crítica y no pasa del mínimo.
-- Es la misma condición que usa el backend (backend/app/routers/inventario.py).
-- Se ejecuta UNA sola vez.
CREATE VIEW "BD".v_stock_bajo AS
SELECT id_pieza,
       nombre,
       cantidad,
       stock_minimo,
       stock_minimo - cantidad AS faltan,
       CASE
           WHEN cantidad = 0 OR cantidad * 2 <= stock_minimo THEN 'Critico'
           ELSE 'Stock bajo'
       END AS nivel
FROM "BD".inventario
WHERE cantidad <= stock_minimo;


-- 4.2 Usar la vista como si fuera una tabla: las críticas primero.
SELECT nombre, cantidad, stock_minimo, faltan, nivel
FROM v_stock_bajo
ORDER BY nivel, cantidad, nombre;
