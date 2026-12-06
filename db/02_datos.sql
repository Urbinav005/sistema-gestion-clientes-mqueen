--
-- PostgreSQL database dump
--

\restrict jKNejyOjVieT3XOgS7fYJeTy9zxHvZzgsYZXqI9glTWla1ALitX45VZEV4nROPz

-- Dumped from database version 18.6
-- Dumped by pg_dump version 18.6

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: clientes; Type: TABLE DATA; Schema: BD; Owner: -
--

COPY "BD".clientes (id_cliente, nombre, telefono, correo, creado_en, activo) FROM stdin;
7	Luis Fernando Castro	6185678901	lf.castro@gmail.com	2026-11-02 11:14:00.14316	t
3	Juan Perez Martinez	6181234567	juan.perez@gmail.com	2026-09-13 11:14:00.14316	t
4	Maria Lopez Hernandez	6182345678	maria.lopez@hotmail.com	2026-09-28 11:14:00.14316	t
5	Carlos Ramirez Soto	6183456789	carlos.ramirez@gmail.com	2026-10-13 11:14:00.14316	t
6	Ana Gutierrez Flores	6184567890	ana.gtz@outlook.com	2026-10-23 11:14:00.14316	t
8	Sofia Morales Rios	6186789012	sofia.morales@gmail.com	2026-11-09 11:14:00.14316	t
1	Roberto Lopez Garcia	6187014532	roberto.lopez@gmail.com	2026-10-22 12:05:34.624903	t
2	Laura Diaz Medina	6187120948	\N	2026-10-22 12:05:34.624903	t
1511	Jorge Alberto Reyes	6182998500	jorge.alberto@outlook.com	2026-10-31 18:45:00	t
1512	Patricia Salazar Vega	6189236009	patricia.salazar@yahoo.com.mx	2026-09-15 13:00:00	t
1513	Miguel Angel Torres	6188543956	miguel.angel@gmail.com	2026-10-16 15:30:00	t
1514	Gabriela Ortiz Luna	6186832730	\N	2026-11-13 10:30:00	t
1515	Fernando Herrera Diaz	6185825159	fernando.herrera@yahoo.com.mx	2026-09-12 14:30:00	t
1516	Veronica Medina Cruz	6188735513	veronica.medina@yahoo.com.mx	2026-09-10 15:45:00	t
1517	Ricardo Navarro Gil	6187679821	ricardo.navarro@outlook.com	2026-09-21 18:15:00	t
1518	Claudia Ibarra Rosas	6183164241	claudia.ibarra@gmail.com	2026-12-01 16:15:00	t
1519	Alejandro Fuentes Mora	6189088515	\N	2026-12-01 16:30:00	t
1520	Daniela Cardenas Ruiz	6187745788	daniela.cardenas@outlook.com	2026-12-02 15:15:00	t
1521	Hector Villarreal Pena	6185938778	hector.villarreal@outlook.com	2026-12-02 14:15:00	t
1522	Monica Acosta Ramos	6185363930	monica.acosta@yahoo.com.mx	2026-12-02 17:00:00	t
1523	Raul Espinoza Leon	6185866552	raul.espinoza@outlook.com	2026-12-01 17:30:00	t
1524	Adriana Campos Vargas	6188598748	\N	2026-09-13 13:45:00	t
1525	Oscar Delgado Rivas	6187209730	oscar.delgado@gmail.com	2026-10-24 16:00:00	t
1526	Lorena Sandoval Meza	6182546333	lorena.sandoval@gmail.com	2026-10-19 12:00:00	t
1527	Arturo Valdez Lara	6181749254	arturo.valdez@outlook.com	2026-10-25 09:30:00	t
1528	Brenda Contreras Paz	6189254204	brenda.contreras@hotmail.com	2026-11-16 10:45:00	t
1529	Eduardo Rangel Soto	6183686393	\N	2026-12-02 15:15:00	t
1530	Karla Dominguez Avila	6189724671	karla.dominguez@hotmail.com	2026-09-20 09:30:00	t
1531	Sergio Aguilar Nunez	6186929115	sergio.aguilar@gmail.com	2026-11-16 16:30:00	t
1532	Elena Cervantes Rojas	6183036298	elena.cervantes@yahoo.com.mx	2026-10-19 18:15:00	t
1533	Manuel Guerrero Pino	6188274727	manuel.guerrero@outlook.com	2026-12-01 09:15:00	t
1534	Rosa Maria Ochoa	6183908563	\N	2026-12-01 12:45:00	t
1535	Ivan Bautista Salas	6181343426	ivan.bautista@hotmail.com	2026-10-17 11:45:00	t
1536	Teresa Montes Lugo	6185576940	teresa.montes@yahoo.com.mx	2026-12-01 13:15:00	t
1537	Javier Zamora Chavez	6186772469	javier.zamora@hotmail.com	2026-11-16 16:15:00	t
1538	Liliana Bustos Haro	6186465836	liliana.bustos@yahoo.com.mx	2026-09-22 12:15:00	t
1539	Roberto Carlos Nava	6181082306	\N	2026-12-02 17:15:00	t
1540	Silvia Pacheco Quiroz	6181456084	silvia.pacheco@outlook.com	2026-09-13 18:30:00	t
1541	Andres Solis Marin	6184597623	andres.solis@outlook.com	2026-09-26 13:00:00	t
1542	Diana Robles Castillo	6188315753	diana.robles@hotmail.com	2026-10-22 10:30:00	t
1543	Victor Manuel Esparza	6185643699	victor.manuel@gmail.com	2026-11-11 13:00:00	t
1544	Norma Tapia Aguirre	6181232708	\N	2026-12-02 09:00:00	t
1545	Ernesto Galindo Cano	6182618161	ernesto.galindo@hotmail.com	2026-11-04 14:45:00	t
1546	Alicia Beltran Mejia	6181637716	alicia.beltran@yahoo.com.mx	2026-12-02 10:30:00	t
1547	Francisco Javier Luna	6189409777	francisco.javier@outlook.com	2026-09-20 15:00:00	t
1548	Mariana Escobar Silva	6185721627	mariana.escobar@outlook.com	2026-11-25 15:30:00	t
1549	Gustavo Arellano Vela	6181340075	\N	2026-09-25 10:15:00	t
1550	Beatriz Ponce Cortes	6183058316	beatriz.ponce@gmail.com	2026-11-17 09:45:00	t
1551	Enrique Saucedo Ayala	6183118925	enrique.saucedo@outlook.com	2026-12-01 12:15:00	t
1552	Paola Murillo Garza	6184078067	paola.murillo@gmail.com	2026-11-30 11:15:00	t
\.


--
-- Data for Name: vehiculos; Type: TABLE DATA; Schema: BD; Owner: -
--

COPY "BD".vehiculos (id_vehiculo, id_cliente, placas, marca, modelo, anio, kilometraje, activo) FROM stdin;
1	1	ABC-123-X	Nissan	Versa	2018	85000	t
2	2	XYZ-987-Z	Chevrolet	Aveo	2015	120000	t
3	3	FGH-123-A	Nissan	Versa	2018	85000	t
4	3	FGH-456-B	Chevrolet	Aveo	2015	132000	t
5	4	DUR-789-C	Volkswagen	Jetta	2020	54000	t
6	5	DUR-321-D	Ford	Ranger	2019	97000	t
7	6	FMX-654-E	Toyota	Corolla	2021	41000	t
8	7	FMX-987-F	Honda	Civic	2017	110000	t
9	8	DGO-111-G	Kia	Rio	2022	23000	t
1337	1511	CHH-100-A	Nissan	Versa	2008	243630	t
1338	1512	DGO-107-B	Kia	Forte	2021	66610	t
1339	1513	CHH-114-C	Chevrolet	Spark	2010	190992	t
1340	1514	DGO-121-D	Nissan	Sentra	2024	26690	t
1341	1515	DUR-128-E	Mazda	3	2018	79368	t
1342	1516	FRT-135-F	Volkswagen	Vento	2023	29865	t
1343	1517	DGO-142-G	Mazda	3	2012	217532	t
1344	1518	FRT-149-H	Volkswagen	Vento	2016	146300	t
1345	1519	GDL-156-I	Toyota	Hilux	2019	115668	t
1346	1520	FRT-163-J	Hyundai	Accent	2023	42342	t
1347	1521	GDL-170-K	Chevrolet	Silverado	2021	57595	t
1348	1522	GDL-177-L	Nissan	Versa	2019	123004	t
1349	1523	DGO-184-M	Nissan	Sentra	2013	134927	t
1350	1524	DUR-191-N	Toyota	Hilux	2016	112600	t
1351	1525	CHH-198-O	Nissan	Versa	2014	168300	t
1352	1526	CHH-205-P	Nissan	Sentra	2020	91410	t
1353	1527	DUR-212-Q	Mazda	3	2013	225355	t
1354	1528	DGO-219-R	Nissan	March	2012	215264	t
1355	1529	DUR-226-S	Hyundai	Accent	2016	140850	t
1356	1530	DGO-233-T	Dodge	Attitude	2014	139884	t
1357	1531	FRT-240-U	Ford	Figo	2017	133668	t
1358	1532	CHH-247-V	Honda	Civic	2014	109848	t
1359	1533	CHH-254-W	Kia	Forte	2021	74135	t
1360	1534	FRT-261-X	Chevrolet	Silverado	2024	18966	t
1361	1535	DUR-268-Y	Toyota	Corolla	2012	163590	t
1362	1536	DGO-275-Z	Chevrolet	Aveo	2024	18064	t
1363	1537	FRT-282-A	Nissan	March	2019	97706	t
1364	1538	FRT-289-B	Hyundai	Accent	2012	182910	t
1365	1539	DUR-296-C	Chevrolet	Aveo	2018	135512	t
1366	1540	CHH-303-D	Nissan	March	2020	79806	t
1367	1541	GDL-310-E	Ford	Figo	2011	220470	t
1368	1542	FRT-317-F	Kia	Forte	2011	262530	t
1369	1543	DUR-324-G	Toyota	Hilux	2022	58616	t
1370	1544	DGO-331-H	Nissan	March	2010	273712	t
1371	1545	DGO-338-I	Ford	Ranger	2015	129338	t
1372	1546	DGO-345-J	Honda	CR-V	2024	28868	t
1373	1547	FRT-352-K	Kia	Forte	2020	84834	t
1374	1548	DGO-359-L	Volkswagen	Jetta	2022	50428	t
1375	1549	FRT-366-M	Toyota	Hilux	2021	76260	t
1376	1550	GDL-373-N	Chevrolet	Spark	2022	44360	t
1377	1551	DGO-380-O	Ford	Ranger	2018	87440	t
1378	1552	FRT-387-P	Ford	Ranger	2022	53276	t
1379	1511	DGO-394-Q	Hyundai	Accent	2016	128380	t
1380	1518	DGO-401-R	Chevrolet	Spark	2011	200835	t
1381	1531	GDL-408-S	Dodge	Attitude	2022	62292	t
\.


--
-- Data for Name: citas; Type: TABLE DATA; Schema: BD; Owner: -
--

COPY "BD".citas (id_cita, id_vehiculo, fecha, motivo, estado, costo_mano_obra) FROM stdin;
1	1	2026-10-20 10:00:00	Cambio de aceite	Terminada	200.00
4	3	2026-10-03 11:17:48.389736	Cambio de aceite y filtro	Terminada	250.00
5	5	2026-10-18 11:17:48.389736	Cambio de balatas delanteras	Terminada	450.00
8	7	2026-11-12 10:00:00	Servicio de 40,000 km	Pendiente	700.00
2	2	2026-10-22 12:00:00	Revision de frenos	En proceso	400.00
6	6	2026-10-31 11:17:48.389736	Afinacion mayor	Terminada	900.00
7	4	2026-11-10 11:17:48.389736	Ruido en suspension	En proceso	600.00
9	8	2026-11-12 13:30:00	Revision de frenos	Pendiente	350.00
10	9	2026-11-15 11:17:48.389736	Cambio de bateria	Pendiente	150.00
1045	1337	2026-10-02 15:30:00	Cambio de aceite y filtro	Terminada	350.00
1046	1339	2026-10-07 09:30:00	Cambio de aceite sintetico	Terminada	350.00
1047	1341	2026-10-14 11:00:00	Afinacion menor	Terminada	650.00
1048	1343	2026-10-22 13:30:00	Afinacion mayor	Terminada	950.00
1049	1345	2026-10-27 11:30:00	Cambio de focos delanteros	Terminada	150.00
1050	1347	2026-10-28 16:30:00	Revision general y fusibles	Terminada	300.00
1051	1349	2026-11-01 17:30:00	Cambio de plumas limpiaparabrisas	Terminada	100.00
1052	1351	2026-11-03 09:00:00	Servicio de transmision	Terminada	800.00
1053	1353	2026-11-04 12:00:00	Carga de aire acondicionado	Terminada	450.00
1054	1355	2026-11-05 13:30:00	Cambio de anticongelante	Terminada	400.00
1055	1357	2026-11-10 09:00:00	Cambio de focos traseros	Terminada	150.00
1056	1359	2026-11-12 17:30:00	Cambio de discos delanteros	Terminada	900.00
1057	1361	2026-11-13 15:00:00	Alineacion y terminal de direccion	Terminada	600.00
1058	1363	2026-11-15 12:00:00	Cambio de aceite y filtro	Terminada	350.00
1059	1365	2026-11-18 10:00:00	Cambio de aceite sintetico	Terminada	350.00
1060	1367	2026-11-19 15:00:00	Afinacion menor	Terminada	650.00
1061	1369	2026-11-24 17:00:00	Afinacion mayor	Terminada	950.00
1062	1371	2026-11-28 11:30:00	Cambio de focos delanteros	Terminada	150.00
1063	1373	2026-11-29 10:30:00	Revision general y fusibles	Terminada	300.00
1064	1342	2026-10-27 10:00:00	Revision de ruido en frenos	Cancelada	0.00
1065	1348	2026-11-21 16:30:00	Cambio de aceite y filtro	Cancelada	0.00
1066	1338	2026-12-08 10:00:00	Afinacion menor	Pendiente	650.00
1067	1340	2026-12-09 09:00:00	Cambio de aceite y filtro	Pendiente	350.00
1068	1346	2026-12-09 11:00:00	Revision de frenos	Pendiente	400.00
1069	1352	2026-12-09 13:00:00	Afinacion mayor	Pendiente	950.00
1070	1364	2026-12-09 16:30:00	Cambio de anticongelante	Pendiente	400.00
\.


--
-- Data for Name: inventario; Type: TABLE DATA; Schema: BD; Owner: -
--

COPY "BD".inventario (id_pieza, nombre, descripcion, cantidad, stock_minimo, precio_unitario) FROM stdin;
6	Filtro de aire	Filtro de aire de motor	4	8	210.00
24	Tambor de freno trasero	Tambor para freno trasero de auto compacto	2	2	690.00
25	Banda de accesorios	Banda serpentina multi-V	6	3	340.00
26	Bomba de agua	Bomba de agua para motor 1.6 L	2	2	1250.00
27	Termostato	Termostato de 82 grados con empaque	5	3	260.00
28	Manguera de radiador superior	Manguera de hule reforzado	4	2	310.00
29	Radiador	Radiador de aluminio para auto compacto	1	1	2850.00
30	Amortiguador trasero	Amortiguador de gas	4	2	980.00
33	Balero de rueda delantera	Balero doble de bolas	3	2	560.00
35	Alternador remanufacturado	Alternador de 90 amperes	1	1	3400.00
7	Balatas delanteras	Juego de balatas ceramicas	6	4	650.00
11	Liquido de frenos DOT 4	Botella de 350 ml	3	5	140.00
12	Banda de distribucion	Banda de tiempo para motor 1.6 L	5	2	980.00
13	Bateria 12V 45Ah	Bateria libre de mantenimiento	1	3	2350.00
14	Amortiguador delantero	Amortiguador hidraulico	4	2	1150.00
19	Filtro de cabina	Filtro de aire acondicionado con carbon activado	5	6	230.00
21	Cables de bujia (juego)	Juego de 4 cables de alta tension	3	2	520.00
22	Bobina de encendido	Bobina individual tipo lapiz	4	3	890.00
31	Rotula inferior	Rotula de suspension delantera	0	2	420.00
34	Bateria 12V 60Ah	Bateria libre de mantenimiento para sedan y SUV	2	2	2890.00
8	Balatas traseras	Juego de balatas organicas	2	4	520.00
4	Aceite 5W-30 (1 L)	Aceite sintetico multigrado	24	15	165.00
5	Filtro de aceite	Filtro universal para autos compactos	6	10	120.00
9	Bujia de iridio	Bujia NGK de iridio	12	12	95.00
10	Anticongelante (1 galon)	Anticongelante/refrigerante 50/50	8	6	280.00
15	Foco H4	Foco halogeno para faro	14	6	85.00
16	Aceite 10W-40 (1 L)	Aceite semisintetico para motores con alto kilometraje	22	12	145.00
17	Aceite de transmision ATF (1 L)	Aceite para transmision automatica	6	6	185.00
18	Filtro de gasolina	Filtro de combustible en linea	5	6	180.00
20	Bujia de cobre	Bujia estandar NGK	24	16	45.00
23	Disco de freno delantero	Disco ventilado, pieza individual	4	4	780.00
32	Terminal de direccion	Terminal exterior de direccion	5	4	290.00
36	Foco H7	Foco halogeno para luz baja	12	6	110.00
37	Plumas limpiaparabrisas (par)	Par de plumas de 20 y 22 pulgadas	9	4	240.00
38	Fusibles surtidos (caja)	Caja con 60 fusibles tipo cuchilla	6	3	95.00
39	Refrigerante R-134a (lata)	Lata de 340 g para aire acondicionado	8	4	165.00
\.


--
-- Data for Name: citas_inventario; Type: TABLE DATA; Schema: BD; Owner: -
--

COPY "BD".citas_inventario (id_cita, id_pieza, cantidad, precio_unitario) FROM stdin;
4	5	1	120.00
4	4	4	165.00
5	11	1	140.00
5	7	1	650.00
6	9	4	95.00
6	6	1	210.00
6	5	1	120.00
6	4	5	165.00
7	14	2	1150.00
1	4	4	150.00
1	5	1	120.00
2	7	1	550.00
1045	16	4	145.00
1045	5	1	120.00
1046	4	4	165.00
1046	5	1	120.00
1047	20	4	45.00
1047	18	1	180.00
1048	9	4	95.00
1048	5	1	120.00
1048	4	4	165.00
1049	15	2	85.00
1050	38	1	95.00
1051	37	1	240.00
1052	17	4	185.00
1053	39	1	165.00
1054	10	1	280.00
1055	36	2	110.00
1056	23	2	780.00
1057	32	1	290.00
1058	16	4	145.00
1058	5	1	120.00
1059	4	4	165.00
1059	5	1	120.00
1060	20	4	45.00
1060	18	1	180.00
1061	9	4	95.00
1061	5	1	120.00
1061	4	4	165.00
1062	15	2	85.00
1063	38	1	95.00
\.


--
-- Name: administrador_id_admin_seq; Type: SEQUENCE SET; Schema: BD; Owner: -
--

SELECT pg_catalog.setval('"BD".administrador_id_admin_seq', 303, true);


--
-- Name: citas_id_cita_seq; Type: SEQUENCE SET; Schema: BD; Owner: -
--

SELECT pg_catalog.setval('"BD".citas_id_cita_seq', 1116, true);


--
-- Name: clientes_id_cliente_seq; Type: SEQUENCE SET; Schema: BD; Owner: -
--

SELECT pg_catalog.setval('"BD".clientes_id_cliente_seq', 1613, true);


--
-- Name: inventario_id_pieza_seq; Type: SEQUENCE SET; Schema: BD; Owner: -
--

SELECT pg_catalog.setval('"BD".inventario_id_pieza_seq', 1819, true);


--
-- Name: vehiculos_id_vehiculo_seq; Type: SEQUENCE SET; Schema: BD; Owner: -
--

SELECT pg_catalog.setval('"BD".vehiculos_id_vehiculo_seq', 1435, true);


--
-- PostgreSQL database dump complete
--

\unrestrict jKNejyOjVieT3XOgS7fYJeTy9zxHvZzgsYZXqI9glTWla1ALitX45VZEV4nROPz

