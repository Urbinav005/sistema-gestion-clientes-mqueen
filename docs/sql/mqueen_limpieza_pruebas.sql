-- Limpieza de los datos que quedaron de las pruebas manuales (ejecutada el 2026-12-03).
-- REGISTRO HISTÓRICO: ya se ejecutó. NO se vuelve a correr.
-- Antes de borrar se guardó un respaldo de las filas (archivo local, no se sube).
-- La cita 972 era la única con refacciones y ya estaba Cancelada: su pieza ya había
-- regresado al inventario (RN-10), así que no hubo que devolver nada.
BEGIN;

-- Borrado en orden: hijo antes que padre (no se usan cascadas)
DELETE FROM "BD".citas_inventario WHERE id_cita IN (480, 877, 878, 971, 972);   -- 1 fila
DELETE FROM "BD".citas            WHERE id_cita IN (480, 877, 878, 971, 972);   -- 5 filas
DELETE FROM "BD".vehiculos        WHERE id_vehiculo IN (647, 1127, 1236, 1237); -- 4 filas
DELETE FROM "BD".clientes         WHERE id_cliente IN (742, 1283, 1406, 1407);  -- 4 filas
DELETE FROM "BD".inventario       WHERE id_pieza IN (865, 1434);                -- 2 filas, sin usos

-- Conteos esperados después: 8 clientes, 9 vehículos, 9 citas, 36 refacciones, 12 renglones
COMMIT;
