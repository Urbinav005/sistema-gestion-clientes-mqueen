-- Datos de demostración para la presentación (A05 meta M3: 50 clientes y 30 órdenes; A09: 10 o más por tabla).
-- REGISTRO HISTÓRICO: se ejecuta una sola vez sobre la base ya limpia. NO se vuelve a correr.
-- Todos los nombres, teléfonos, correos y placas son ficticios.
-- Las refacciones de las citas usan el precio actual (RN-08) y se descuentan del inventario
-- en la misma transacción (RN-07). Si alguna cantidad quedara negativa, el CHECK (RN-04) deshace todo.
BEGIN;

-- 1. Nombres realistas para los dos clientes de ejemplo del catálogo original
UPDATE "BD".clientes SET nombre = 'Roberto Lopez Garcia', telefono = '6187014532', correo = 'roberto.lopez@gmail.com' WHERE id_cliente = 1 AND nombre = 'Cliente Ejemplo Uno';
UPDATE "BD".clientes SET nombre = 'Laura Diaz Medina', telefono = '6187120948' WHERE id_cliente = 2 AND nombre = 'Cliente Ejemplo Dos';

-- 2. 42 clientes nuevos (8 + 42 = 50)
INSERT INTO "BD".clientes (nombre, telefono, correo, creado_en) VALUES
  ('Jorge Alberto Reyes', '6182998500', 'jorge.alberto@outlook.com', '2026-10-31 18:45:00'),
  ('Patricia Salazar Vega', '6189236009', 'patricia.salazar@yahoo.com.mx', '2026-09-15 13:00:00'),
  ('Miguel Angel Torres', '6188543956', 'miguel.angel@gmail.com', '2026-10-16 15:30:00'),
  ('Gabriela Ortiz Luna', '6186832730', NULL, '2026-11-13 10:30:00'),
  ('Fernando Herrera Diaz', '6185825159', 'fernando.herrera@yahoo.com.mx', '2026-09-12 14:30:00'),
  ('Veronica Medina Cruz', '6188735513', 'veronica.medina@yahoo.com.mx', '2026-09-10 15:45:00'),
  ('Ricardo Navarro Gil', '6187679821', 'ricardo.navarro@outlook.com', '2026-09-21 18:15:00'),
  ('Claudia Ibarra Rosas', '6183164241', 'claudia.ibarra@gmail.com', '2026-12-01 16:15:00'),
  ('Alejandro Fuentes Mora', '6189088515', NULL, '2026-12-01 16:30:00'),
  ('Daniela Cardenas Ruiz', '6187745788', 'daniela.cardenas@outlook.com', '2026-12-02 15:15:00'),
  ('Hector Villarreal Pena', '6185938778', 'hector.villarreal@outlook.com', '2026-12-02 14:15:00'),
  ('Monica Acosta Ramos', '6185363930', 'monica.acosta@yahoo.com.mx', '2026-12-02 17:00:00'),
  ('Raul Espinoza Leon', '6185866552', 'raul.espinoza@outlook.com', '2026-12-01 17:30:00'),
  ('Adriana Campos Vargas', '6188598748', NULL, '2026-09-13 13:45:00'),
  ('Oscar Delgado Rivas', '6187209730', 'oscar.delgado@gmail.com', '2026-10-24 16:00:00'),
  ('Lorena Sandoval Meza', '6182546333', 'lorena.sandoval@gmail.com', '2026-10-19 12:00:00'),
  ('Arturo Valdez Lara', '6181749254', 'arturo.valdez@outlook.com', '2026-10-25 09:30:00'),
  ('Brenda Contreras Paz', '6189254204', 'brenda.contreras@hotmail.com', '2026-11-16 10:45:00'),
  ('Eduardo Rangel Soto', '6183686393', NULL, '2026-12-02 15:15:00'),
  ('Karla Dominguez Avila', '6189724671', 'karla.dominguez@hotmail.com', '2026-09-20 09:30:00'),
  ('Sergio Aguilar Nunez', '6186929115', 'sergio.aguilar@gmail.com', '2026-11-16 16:30:00'),
  ('Elena Cervantes Rojas', '6183036298', 'elena.cervantes@yahoo.com.mx', '2026-10-19 18:15:00'),
  ('Manuel Guerrero Pino', '6188274727', 'manuel.guerrero@outlook.com', '2026-12-01 09:15:00'),
  ('Rosa Maria Ochoa', '6183908563', NULL, '2026-12-01 12:45:00'),
  ('Ivan Bautista Salas', '6181343426', 'ivan.bautista@hotmail.com', '2026-10-17 11:45:00'),
  ('Teresa Montes Lugo', '6185576940', 'teresa.montes@yahoo.com.mx', '2026-12-01 13:15:00'),
  ('Javier Zamora Chavez', '6186772469', 'javier.zamora@hotmail.com', '2026-11-16 16:15:00'),
  ('Liliana Bustos Haro', '6186465836', 'liliana.bustos@yahoo.com.mx', '2026-09-22 12:15:00'),
  ('Roberto Carlos Nava', '6181082306', NULL, '2026-12-02 17:15:00'),
  ('Silvia Pacheco Quiroz', '6181456084', 'silvia.pacheco@outlook.com', '2026-09-13 18:30:00'),
  ('Andres Solis Marin', '6184597623', 'andres.solis@outlook.com', '2026-09-26 13:00:00'),
  ('Diana Robles Castillo', '6188315753', 'diana.robles@hotmail.com', '2026-10-22 10:30:00'),
  ('Victor Manuel Esparza', '6185643699', 'victor.manuel@gmail.com', '2026-11-11 13:00:00'),
  ('Norma Tapia Aguirre', '6181232708', NULL, '2026-12-02 09:00:00'),
  ('Ernesto Galindo Cano', '6182618161', 'ernesto.galindo@hotmail.com', '2026-11-04 14:45:00'),
  ('Alicia Beltran Mejia', '6181637716', 'alicia.beltran@yahoo.com.mx', '2026-12-02 10:30:00'),
  ('Francisco Javier Luna', '6189409777', 'francisco.javier@outlook.com', '2026-09-20 15:00:00'),
  ('Mariana Escobar Silva', '6185721627', 'mariana.escobar@outlook.com', '2026-11-25 15:30:00'),
  ('Gustavo Arellano Vela', '6181340075', NULL, '2026-09-25 10:15:00'),
  ('Beatriz Ponce Cortes', '6183058316', 'beatriz.ponce@gmail.com', '2026-11-17 09:45:00'),
  ('Enrique Saucedo Ayala', '6183118925', 'enrique.saucedo@outlook.com', '2026-12-01 12:15:00'),
  ('Paola Murillo Garza', '6184078067', 'paola.murillo@gmail.com', '2026-11-30 11:15:00');

-- 3. 45 vehículos nuevos (uno por cliente nuevo y un segundo vehículo para 3 de ellos)
INSERT INTO "BD".vehiculos (id_cliente, placas, marca, modelo, anio, kilometraje)
SELECT c.id_cliente, v.placas, v.marca, v.modelo, v.anio, v.km FROM (VALUES
  ('Jorge Alberto Reyes', 'CHH-100-A', 'Nissan', 'Versa', 2008, 243630),
  ('Patricia Salazar Vega', 'DGO-107-B', 'Kia', 'Forte', 2021, 66610),
  ('Miguel Angel Torres', 'CHH-114-C', 'Chevrolet', 'Spark', 2010, 190992),
  ('Gabriela Ortiz Luna', 'DGO-121-D', 'Nissan', 'Sentra', 2024, 26690),
  ('Fernando Herrera Diaz', 'DUR-128-E', 'Mazda', '3', 2018, 79368),
  ('Veronica Medina Cruz', 'FRT-135-F', 'Volkswagen', 'Vento', 2023, 29865),
  ('Ricardo Navarro Gil', 'DGO-142-G', 'Mazda', '3', 2012, 217532),
  ('Claudia Ibarra Rosas', 'FRT-149-H', 'Volkswagen', 'Vento', 2016, 146300),
  ('Alejandro Fuentes Mora', 'GDL-156-I', 'Toyota', 'Hilux', 2019, 115668),
  ('Daniela Cardenas Ruiz', 'FRT-163-J', 'Hyundai', 'Accent', 2023, 42342),
  ('Hector Villarreal Pena', 'GDL-170-K', 'Chevrolet', 'Silverado', 2021, 57595),
  ('Monica Acosta Ramos', 'GDL-177-L', 'Nissan', 'Versa', 2019, 123004),
  ('Raul Espinoza Leon', 'DGO-184-M', 'Nissan', 'Sentra', 2013, 134927),
  ('Adriana Campos Vargas', 'DUR-191-N', 'Toyota', 'Hilux', 2016, 112600),
  ('Oscar Delgado Rivas', 'CHH-198-O', 'Nissan', 'Versa', 2014, 168300),
  ('Lorena Sandoval Meza', 'CHH-205-P', 'Nissan', 'Sentra', 2020, 91410),
  ('Arturo Valdez Lara', 'DUR-212-Q', 'Mazda', '3', 2013, 225355),
  ('Brenda Contreras Paz', 'DGO-219-R', 'Nissan', 'March', 2012, 215264),
  ('Eduardo Rangel Soto', 'DUR-226-S', 'Hyundai', 'Accent', 2016, 140850),
  ('Karla Dominguez Avila', 'DGO-233-T', 'Dodge', 'Attitude', 2014, 139884),
  ('Sergio Aguilar Nunez', 'FRT-240-U', 'Ford', 'Figo', 2017, 133668),
  ('Elena Cervantes Rojas', 'CHH-247-V', 'Honda', 'Civic', 2014, 109848),
  ('Manuel Guerrero Pino', 'CHH-254-W', 'Kia', 'Forte', 2021, 74135),
  ('Rosa Maria Ochoa', 'FRT-261-X', 'Chevrolet', 'Silverado', 2024, 18966),
  ('Ivan Bautista Salas', 'DUR-268-Y', 'Toyota', 'Corolla', 2012, 163590),
  ('Teresa Montes Lugo', 'DGO-275-Z', 'Chevrolet', 'Aveo', 2024, 18064),
  ('Javier Zamora Chavez', 'FRT-282-A', 'Nissan', 'March', 2019, 97706),
  ('Liliana Bustos Haro', 'FRT-289-B', 'Hyundai', 'Accent', 2012, 182910),
  ('Roberto Carlos Nava', 'DUR-296-C', 'Chevrolet', 'Aveo', 2018, 135512),
  ('Silvia Pacheco Quiroz', 'CHH-303-D', 'Nissan', 'March', 2020, 79806),
  ('Andres Solis Marin', 'GDL-310-E', 'Ford', 'Figo', 2011, 220470),
  ('Diana Robles Castillo', 'FRT-317-F', 'Kia', 'Forte', 2011, 262530),
  ('Victor Manuel Esparza', 'DUR-324-G', 'Toyota', 'Hilux', 2022, 58616),
  ('Norma Tapia Aguirre', 'DGO-331-H', 'Nissan', 'March', 2010, 273712),
  ('Ernesto Galindo Cano', 'DGO-338-I', 'Ford', 'Ranger', 2015, 129338),
  ('Alicia Beltran Mejia', 'DGO-345-J', 'Honda', 'CR-V', 2024, 28868),
  ('Francisco Javier Luna', 'FRT-352-K', 'Kia', 'Forte', 2020, 84834),
  ('Mariana Escobar Silva', 'DGO-359-L', 'Volkswagen', 'Jetta', 2022, 50428),
  ('Gustavo Arellano Vela', 'FRT-366-M', 'Toyota', 'Hilux', 2021, 76260),
  ('Beatriz Ponce Cortes', 'GDL-373-N', 'Chevrolet', 'Spark', 2022, 44360),
  ('Enrique Saucedo Ayala', 'DGO-380-O', 'Ford', 'Ranger', 2018, 87440),
  ('Paola Murillo Garza', 'FRT-387-P', 'Ford', 'Ranger', 2022, 53276),
  ('Jorge Alberto Reyes', 'DGO-394-Q', 'Hyundai', 'Accent', 2016, 128380),
  ('Claudia Ibarra Rosas', 'DGO-401-R', 'Chevrolet', 'Spark', 2011, 200835),
  ('Sergio Aguilar Nunez', 'GDL-408-S', 'Dodge', 'Attitude', 2022, 62292)
) AS v(nombre, placas, marca, modelo, anio, km)
JOIN "BD".clientes c ON c.nombre = v.nombre;

-- 4. 26 citas nuevas (9 + 26 = 35): 19 Terminadas con refacciones, 2 Canceladas,
--    1 Pendiente para el 8 de diciembre y 4 Pendientes para el día de la presentación (9 de diciembre)
WITH c AS (
  INSERT INTO "BD".citas (id_vehiculo, fecha, motivo, estado, costo_mano_obra)
  SELECT id_vehiculo, '2026-10-02 15:30:00', 'Cambio de aceite y filtro', 'Terminada', 350.00 FROM "BD".vehiculos WHERE placas = 'CHH-100-A'
  RETURNING id_cita)
INSERT INTO "BD".citas_inventario (id_cita, id_pieza, cantidad, precio_unitario)
SELECT c.id_cita, r.id_pieza, r.cantidad, r.precio FROM c, (VALUES (16, 4, 145.00), (5, 1, 120.00)) AS r(id_pieza, cantidad, precio);
WITH c AS (
  INSERT INTO "BD".citas (id_vehiculo, fecha, motivo, estado, costo_mano_obra)
  SELECT id_vehiculo, '2026-10-07 09:30:00', 'Cambio de aceite sintetico', 'Terminada', 350.00 FROM "BD".vehiculos WHERE placas = 'CHH-114-C'
  RETURNING id_cita)
INSERT INTO "BD".citas_inventario (id_cita, id_pieza, cantidad, precio_unitario)
SELECT c.id_cita, r.id_pieza, r.cantidad, r.precio FROM c, (VALUES (4, 4, 165.00), (5, 1, 120.00)) AS r(id_pieza, cantidad, precio);
WITH c AS (
  INSERT INTO "BD".citas (id_vehiculo, fecha, motivo, estado, costo_mano_obra)
  SELECT id_vehiculo, '2026-10-14 11:00:00', 'Afinacion menor', 'Terminada', 650.00 FROM "BD".vehiculos WHERE placas = 'DUR-128-E'
  RETURNING id_cita)
INSERT INTO "BD".citas_inventario (id_cita, id_pieza, cantidad, precio_unitario)
SELECT c.id_cita, r.id_pieza, r.cantidad, r.precio FROM c, (VALUES (20, 4, 45.00), (18, 1, 180.00)) AS r(id_pieza, cantidad, precio);
WITH c AS (
  INSERT INTO "BD".citas (id_vehiculo, fecha, motivo, estado, costo_mano_obra)
  SELECT id_vehiculo, '2026-10-22 13:30:00', 'Afinacion mayor', 'Terminada', 950.00 FROM "BD".vehiculos WHERE placas = 'DGO-142-G'
  RETURNING id_cita)
INSERT INTO "BD".citas_inventario (id_cita, id_pieza, cantidad, precio_unitario)
SELECT c.id_cita, r.id_pieza, r.cantidad, r.precio FROM c, (VALUES (9, 4, 95.00), (5, 1, 120.00), (4, 4, 165.00)) AS r(id_pieza, cantidad, precio);
WITH c AS (
  INSERT INTO "BD".citas (id_vehiculo, fecha, motivo, estado, costo_mano_obra)
  SELECT id_vehiculo, '2026-10-27 11:30:00', 'Cambio de focos delanteros', 'Terminada', 150.00 FROM "BD".vehiculos WHERE placas = 'GDL-156-I'
  RETURNING id_cita)
INSERT INTO "BD".citas_inventario (id_cita, id_pieza, cantidad, precio_unitario)
SELECT c.id_cita, r.id_pieza, r.cantidad, r.precio FROM c, (VALUES (15, 2, 85.00)) AS r(id_pieza, cantidad, precio);
WITH c AS (
  INSERT INTO "BD".citas (id_vehiculo, fecha, motivo, estado, costo_mano_obra)
  SELECT id_vehiculo, '2026-10-28 16:30:00', 'Revision general y fusibles', 'Terminada', 300.00 FROM "BD".vehiculos WHERE placas = 'GDL-170-K'
  RETURNING id_cita)
INSERT INTO "BD".citas_inventario (id_cita, id_pieza, cantidad, precio_unitario)
SELECT c.id_cita, r.id_pieza, r.cantidad, r.precio FROM c, (VALUES (38, 1, 95.00)) AS r(id_pieza, cantidad, precio);
WITH c AS (
  INSERT INTO "BD".citas (id_vehiculo, fecha, motivo, estado, costo_mano_obra)
  SELECT id_vehiculo, '2026-11-01 17:30:00', 'Cambio de plumas limpiaparabrisas', 'Terminada', 100.00 FROM "BD".vehiculos WHERE placas = 'DGO-184-M'
  RETURNING id_cita)
INSERT INTO "BD".citas_inventario (id_cita, id_pieza, cantidad, precio_unitario)
SELECT c.id_cita, r.id_pieza, r.cantidad, r.precio FROM c, (VALUES (37, 1, 240.00)) AS r(id_pieza, cantidad, precio);
WITH c AS (
  INSERT INTO "BD".citas (id_vehiculo, fecha, motivo, estado, costo_mano_obra)
  SELECT id_vehiculo, '2026-11-03 09:00:00', 'Servicio de transmision', 'Terminada', 800.00 FROM "BD".vehiculos WHERE placas = 'CHH-198-O'
  RETURNING id_cita)
INSERT INTO "BD".citas_inventario (id_cita, id_pieza, cantidad, precio_unitario)
SELECT c.id_cita, r.id_pieza, r.cantidad, r.precio FROM c, (VALUES (17, 4, 185.00)) AS r(id_pieza, cantidad, precio);
WITH c AS (
  INSERT INTO "BD".citas (id_vehiculo, fecha, motivo, estado, costo_mano_obra)
  SELECT id_vehiculo, '2026-11-04 12:00:00', 'Carga de aire acondicionado', 'Terminada', 450.00 FROM "BD".vehiculos WHERE placas = 'DUR-212-Q'
  RETURNING id_cita)
INSERT INTO "BD".citas_inventario (id_cita, id_pieza, cantidad, precio_unitario)
SELECT c.id_cita, r.id_pieza, r.cantidad, r.precio FROM c, (VALUES (39, 1, 165.00)) AS r(id_pieza, cantidad, precio);
WITH c AS (
  INSERT INTO "BD".citas (id_vehiculo, fecha, motivo, estado, costo_mano_obra)
  SELECT id_vehiculo, '2026-11-05 13:30:00', 'Cambio de anticongelante', 'Terminada', 400.00 FROM "BD".vehiculos WHERE placas = 'DUR-226-S'
  RETURNING id_cita)
INSERT INTO "BD".citas_inventario (id_cita, id_pieza, cantidad, precio_unitario)
SELECT c.id_cita, r.id_pieza, r.cantidad, r.precio FROM c, (VALUES (10, 1, 280.00)) AS r(id_pieza, cantidad, precio);
WITH c AS (
  INSERT INTO "BD".citas (id_vehiculo, fecha, motivo, estado, costo_mano_obra)
  SELECT id_vehiculo, '2026-11-10 09:00:00', 'Cambio de focos traseros', 'Terminada', 150.00 FROM "BD".vehiculos WHERE placas = 'FRT-240-U'
  RETURNING id_cita)
INSERT INTO "BD".citas_inventario (id_cita, id_pieza, cantidad, precio_unitario)
SELECT c.id_cita, r.id_pieza, r.cantidad, r.precio FROM c, (VALUES (36, 2, 110.00)) AS r(id_pieza, cantidad, precio);
WITH c AS (
  INSERT INTO "BD".citas (id_vehiculo, fecha, motivo, estado, costo_mano_obra)
  SELECT id_vehiculo, '2026-11-12 17:30:00', 'Cambio de discos delanteros', 'Terminada', 900.00 FROM "BD".vehiculos WHERE placas = 'CHH-254-W'
  RETURNING id_cita)
INSERT INTO "BD".citas_inventario (id_cita, id_pieza, cantidad, precio_unitario)
SELECT c.id_cita, r.id_pieza, r.cantidad, r.precio FROM c, (VALUES (23, 2, 780.00)) AS r(id_pieza, cantidad, precio);
WITH c AS (
  INSERT INTO "BD".citas (id_vehiculo, fecha, motivo, estado, costo_mano_obra)
  SELECT id_vehiculo, '2026-11-13 15:00:00', 'Alineacion y terminal de direccion', 'Terminada', 600.00 FROM "BD".vehiculos WHERE placas = 'DUR-268-Y'
  RETURNING id_cita)
INSERT INTO "BD".citas_inventario (id_cita, id_pieza, cantidad, precio_unitario)
SELECT c.id_cita, r.id_pieza, r.cantidad, r.precio FROM c, (VALUES (32, 1, 290.00)) AS r(id_pieza, cantidad, precio);
WITH c AS (
  INSERT INTO "BD".citas (id_vehiculo, fecha, motivo, estado, costo_mano_obra)
  SELECT id_vehiculo, '2026-11-15 12:00:00', 'Cambio de aceite y filtro', 'Terminada', 350.00 FROM "BD".vehiculos WHERE placas = 'FRT-282-A'
  RETURNING id_cita)
INSERT INTO "BD".citas_inventario (id_cita, id_pieza, cantidad, precio_unitario)
SELECT c.id_cita, r.id_pieza, r.cantidad, r.precio FROM c, (VALUES (16, 4, 145.00), (5, 1, 120.00)) AS r(id_pieza, cantidad, precio);
WITH c AS (
  INSERT INTO "BD".citas (id_vehiculo, fecha, motivo, estado, costo_mano_obra)
  SELECT id_vehiculo, '2026-11-18 10:00:00', 'Cambio de aceite sintetico', 'Terminada', 350.00 FROM "BD".vehiculos WHERE placas = 'DUR-296-C'
  RETURNING id_cita)
INSERT INTO "BD".citas_inventario (id_cita, id_pieza, cantidad, precio_unitario)
SELECT c.id_cita, r.id_pieza, r.cantidad, r.precio FROM c, (VALUES (4, 4, 165.00), (5, 1, 120.00)) AS r(id_pieza, cantidad, precio);
WITH c AS (
  INSERT INTO "BD".citas (id_vehiculo, fecha, motivo, estado, costo_mano_obra)
  SELECT id_vehiculo, '2026-11-19 15:00:00', 'Afinacion menor', 'Terminada', 650.00 FROM "BD".vehiculos WHERE placas = 'GDL-310-E'
  RETURNING id_cita)
INSERT INTO "BD".citas_inventario (id_cita, id_pieza, cantidad, precio_unitario)
SELECT c.id_cita, r.id_pieza, r.cantidad, r.precio FROM c, (VALUES (20, 4, 45.00), (18, 1, 180.00)) AS r(id_pieza, cantidad, precio);
WITH c AS (
  INSERT INTO "BD".citas (id_vehiculo, fecha, motivo, estado, costo_mano_obra)
  SELECT id_vehiculo, '2026-11-24 17:00:00', 'Afinacion mayor', 'Terminada', 950.00 FROM "BD".vehiculos WHERE placas = 'DUR-324-G'
  RETURNING id_cita)
INSERT INTO "BD".citas_inventario (id_cita, id_pieza, cantidad, precio_unitario)
SELECT c.id_cita, r.id_pieza, r.cantidad, r.precio FROM c, (VALUES (9, 4, 95.00), (5, 1, 120.00), (4, 4, 165.00)) AS r(id_pieza, cantidad, precio);
WITH c AS (
  INSERT INTO "BD".citas (id_vehiculo, fecha, motivo, estado, costo_mano_obra)
  SELECT id_vehiculo, '2026-11-28 11:30:00', 'Cambio de focos delanteros', 'Terminada', 150.00 FROM "BD".vehiculos WHERE placas = 'DGO-338-I'
  RETURNING id_cita)
INSERT INTO "BD".citas_inventario (id_cita, id_pieza, cantidad, precio_unitario)
SELECT c.id_cita, r.id_pieza, r.cantidad, r.precio FROM c, (VALUES (15, 2, 85.00)) AS r(id_pieza, cantidad, precio);
WITH c AS (
  INSERT INTO "BD".citas (id_vehiculo, fecha, motivo, estado, costo_mano_obra)
  SELECT id_vehiculo, '2026-11-29 10:30:00', 'Revision general y fusibles', 'Terminada', 300.00 FROM "BD".vehiculos WHERE placas = 'FRT-352-K'
  RETURNING id_cita)
INSERT INTO "BD".citas_inventario (id_cita, id_pieza, cantidad, precio_unitario)
SELECT c.id_cita, r.id_pieza, r.cantidad, r.precio FROM c, (VALUES (38, 1, 95.00)) AS r(id_pieza, cantidad, precio);
INSERT INTO "BD".citas (id_vehiculo, fecha, motivo, estado, costo_mano_obra)
SELECT id_vehiculo, '2026-10-27 10:00:00', 'Revision de ruido en frenos', 'Cancelada', 0.00 FROM "BD".vehiculos WHERE placas = 'FRT-135-F';
INSERT INTO "BD".citas (id_vehiculo, fecha, motivo, estado, costo_mano_obra)
SELECT id_vehiculo, '2026-11-21 16:30:00', 'Cambio de aceite y filtro', 'Cancelada', 0.00 FROM "BD".vehiculos WHERE placas = 'GDL-177-L';
INSERT INTO "BD".citas (id_vehiculo, fecha, motivo, estado, costo_mano_obra)
SELECT id_vehiculo, '2026-12-08 10:00:00', 'Afinacion menor', 'Pendiente', 650.00 FROM "BD".vehiculos WHERE placas = 'DGO-107-B';
INSERT INTO "BD".citas (id_vehiculo, fecha, motivo, estado, costo_mano_obra)
SELECT id_vehiculo, '2026-12-09 09:00:00', 'Cambio de aceite y filtro', 'Pendiente', 350.00 FROM "BD".vehiculos WHERE placas = 'DGO-121-D';
INSERT INTO "BD".citas (id_vehiculo, fecha, motivo, estado, costo_mano_obra)
SELECT id_vehiculo, '2026-12-09 11:00:00', 'Revision de frenos', 'Pendiente', 400.00 FROM "BD".vehiculos WHERE placas = 'FRT-163-J';
INSERT INTO "BD".citas (id_vehiculo, fecha, motivo, estado, costo_mano_obra)
SELECT id_vehiculo, '2026-12-09 13:00:00', 'Afinacion mayor', 'Pendiente', 950.00 FROM "BD".vehiculos WHERE placas = 'CHH-205-P';
INSERT INTO "BD".citas (id_vehiculo, fecha, motivo, estado, costo_mano_obra)
SELECT id_vehiculo, '2026-12-09 16:30:00', 'Cambio de anticongelante', 'Pendiente', 400.00 FROM "BD".vehiculos WHERE placas = 'FRT-289-B';

-- 5. Descuento del inventario por las refacciones usadas (RN-07)
UPDATE "BD".inventario SET cantidad = cantidad - 16 WHERE id_pieza = 4;
UPDATE "BD".inventario SET cantidad = cantidad - 6 WHERE id_pieza = 5;
UPDATE "BD".inventario SET cantidad = cantidad - 8 WHERE id_pieza = 9;
UPDATE "BD".inventario SET cantidad = cantidad - 1 WHERE id_pieza = 10;
UPDATE "BD".inventario SET cantidad = cantidad - 4 WHERE id_pieza = 15;
UPDATE "BD".inventario SET cantidad = cantidad - 8 WHERE id_pieza = 16;
UPDATE "BD".inventario SET cantidad = cantidad - 4 WHERE id_pieza = 17;
UPDATE "BD".inventario SET cantidad = cantidad - 2 WHERE id_pieza = 18;
UPDATE "BD".inventario SET cantidad = cantidad - 8 WHERE id_pieza = 20;
UPDATE "BD".inventario SET cantidad = cantidad - 2 WHERE id_pieza = 23;
UPDATE "BD".inventario SET cantidad = cantidad - 1 WHERE id_pieza = 32;
UPDATE "BD".inventario SET cantidad = cantidad - 2 WHERE id_pieza = 36;
UPDATE "BD".inventario SET cantidad = cantidad - 1 WHERE id_pieza = 37;
UPDATE "BD".inventario SET cantidad = cantidad - 2 WHERE id_pieza = 38;
UPDATE "BD".inventario SET cantidad = cantidad - 1 WHERE id_pieza = 39;

-- Conteos esperados: 50 clientes, 54 vehículos, 35 citas, 36 refacciones
COMMIT;
