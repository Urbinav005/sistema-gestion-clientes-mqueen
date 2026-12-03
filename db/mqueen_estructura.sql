-- =====================================================================
-- Estructura de la base de datos de Mqueen (Taller Auto Green)
-- =====================================================================
-- Qué es: solo la ESTRUCTURA de la base, sin datos: el esquema "BD", sus 6 tablas
-- (administrador, clientes, vehiculos, citas, inventario y citas_inventario),
-- secuencias, llaves primarias y foráneas, UNIQUE y CHECK. No trae clientes ni
-- contraseñas, así que se puede publicar.
--
-- Para qué: crear desde cero una base vacía para el sistema en otra computadora.
-- NO se ejecuta sobre una base que ya tiene el esquema "BD" (fallaría o duplicaría).
--
-- Cómo se usa (PowerShell, PostgreSQL 18; la línea \restrict de abajo la
-- entiende psql 17.6 o superior):
--   createdb -U postgres "Boceto de BD para Mqueen"
--   psql -U postgres -d "Boceto de BD para Mqueen" -f db\mqueen_estructura.sql
--
-- Después hay que crear al administrador (backend\crear_admin.py), porque la
-- base llega sin datos. Los pasos completos están en el README.
--
-- Se generó con:
--   pg_dump -U postgres -d "Boceto de BD para Mqueen" --schema-only -n "\"BD\"" -O -x
-- =====================================================================

--
-- PostgreSQL database dump
--

\restrict WH4PndqFztXoscsOnTbfx3AyEbM6t6nWVihxufCvzkthrtSTeZD0HFncBEUxsfw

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
-- Name: BD; Type: SCHEMA; Schema: -; Owner: -
--

CREATE SCHEMA "BD";


SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: administrador; Type: TABLE; Schema: BD; Owner: -
--

CREATE TABLE "BD".administrador (
    id_admin integer NOT NULL,
    nombre character varying(100) NOT NULL,
    usuario character varying(50) NOT NULL,
    password_hash character varying(255) NOT NULL
);


--
-- Name: administrador_id_admin_seq; Type: SEQUENCE; Schema: BD; Owner: -
--

CREATE SEQUENCE "BD".administrador_id_admin_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: administrador_id_admin_seq; Type: SEQUENCE OWNED BY; Schema: BD; Owner: -
--

ALTER SEQUENCE "BD".administrador_id_admin_seq OWNED BY "BD".administrador.id_admin;


--
-- Name: citas; Type: TABLE; Schema: BD; Owner: -
--

CREATE TABLE "BD".citas (
    id_cita integer NOT NULL,
    id_vehiculo integer NOT NULL,
    fecha timestamp without time zone NOT NULL,
    motivo character varying(255) NOT NULL,
    estado character varying(20) DEFAULT 'Pendiente'::character varying NOT NULL,
    costo_mano_obra numeric(10,2) DEFAULT 0,
    CONSTRAINT citas_costo_mano_obra_check CHECK ((costo_mano_obra >= (0)::numeric)),
    CONSTRAINT citas_estado_check CHECK (((estado)::text = ANY ((ARRAY['Pendiente'::character varying, 'En proceso'::character varying, 'Terminada'::character varying, 'Cancelada'::character varying])::text[])))
);


--
-- Name: citas_id_cita_seq; Type: SEQUENCE; Schema: BD; Owner: -
--

CREATE SEQUENCE "BD".citas_id_cita_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: citas_id_cita_seq; Type: SEQUENCE OWNED BY; Schema: BD; Owner: -
--

ALTER SEQUENCE "BD".citas_id_cita_seq OWNED BY "BD".citas.id_cita;


--
-- Name: citas_inventario; Type: TABLE; Schema: BD; Owner: -
--

CREATE TABLE "BD".citas_inventario (
    id_cita integer NOT NULL,
    id_pieza integer NOT NULL,
    cantidad integer NOT NULL,
    precio_unitario numeric(10,2) NOT NULL,
    CONSTRAINT citas_inventario_cantidad_check CHECK ((cantidad > 0)),
    CONSTRAINT citas_inventario_precio_unitario_check CHECK ((precio_unitario >= (0)::numeric))
);


--
-- Name: clientes; Type: TABLE; Schema: BD; Owner: -
--

CREATE TABLE "BD".clientes (
    id_cliente integer NOT NULL,
    nombre character varying(100) NOT NULL,
    telefono character varying(15) NOT NULL,
    correo character varying(100),
    creado_en timestamp without time zone DEFAULT now() NOT NULL,
    activo boolean DEFAULT true NOT NULL
);


--
-- Name: clientes_id_cliente_seq; Type: SEQUENCE; Schema: BD; Owner: -
--

CREATE SEQUENCE "BD".clientes_id_cliente_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: clientes_id_cliente_seq; Type: SEQUENCE OWNED BY; Schema: BD; Owner: -
--

ALTER SEQUENCE "BD".clientes_id_cliente_seq OWNED BY "BD".clientes.id_cliente;


--
-- Name: inventario; Type: TABLE; Schema: BD; Owner: -
--

CREATE TABLE "BD".inventario (
    id_pieza integer NOT NULL,
    nombre character varying(100) NOT NULL,
    descripcion character varying(255),
    cantidad integer DEFAULT 0 NOT NULL,
    stock_minimo integer DEFAULT 0 NOT NULL,
    precio_unitario numeric(10,2) NOT NULL,
    CONSTRAINT inventario_cantidad_check CHECK ((cantidad >= 0)),
    CONSTRAINT inventario_precio_unitario_check CHECK ((precio_unitario >= (0)::numeric)),
    CONSTRAINT inventario_stock_minimo_check CHECK ((stock_minimo >= 0))
);


--
-- Name: inventario_id_pieza_seq; Type: SEQUENCE; Schema: BD; Owner: -
--

CREATE SEQUENCE "BD".inventario_id_pieza_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: inventario_id_pieza_seq; Type: SEQUENCE OWNED BY; Schema: BD; Owner: -
--

ALTER SEQUENCE "BD".inventario_id_pieza_seq OWNED BY "BD".inventario.id_pieza;


--
-- Name: vehiculos; Type: TABLE; Schema: BD; Owner: -
--

CREATE TABLE "BD".vehiculos (
    id_vehiculo integer NOT NULL,
    id_cliente integer NOT NULL,
    placas character varying(15) NOT NULL,
    marca character varying(50) NOT NULL,
    modelo character varying(50) NOT NULL,
    anio integer,
    kilometraje integer,
    activo boolean DEFAULT true NOT NULL,
    CONSTRAINT vehiculos_anio_check CHECK (((anio >= 1950) AND (anio <= 2100))),
    CONSTRAINT vehiculos_kilometraje_check CHECK ((kilometraje >= 0))
);


--
-- Name: vehiculos_id_vehiculo_seq; Type: SEQUENCE; Schema: BD; Owner: -
--

CREATE SEQUENCE "BD".vehiculos_id_vehiculo_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: vehiculos_id_vehiculo_seq; Type: SEQUENCE OWNED BY; Schema: BD; Owner: -
--

ALTER SEQUENCE "BD".vehiculos_id_vehiculo_seq OWNED BY "BD".vehiculos.id_vehiculo;


--
-- Name: administrador id_admin; Type: DEFAULT; Schema: BD; Owner: -
--

ALTER TABLE ONLY "BD".administrador ALTER COLUMN id_admin SET DEFAULT nextval('"BD".administrador_id_admin_seq'::regclass);


--
-- Name: citas id_cita; Type: DEFAULT; Schema: BD; Owner: -
--

ALTER TABLE ONLY "BD".citas ALTER COLUMN id_cita SET DEFAULT nextval('"BD".citas_id_cita_seq'::regclass);


--
-- Name: clientes id_cliente; Type: DEFAULT; Schema: BD; Owner: -
--

ALTER TABLE ONLY "BD".clientes ALTER COLUMN id_cliente SET DEFAULT nextval('"BD".clientes_id_cliente_seq'::regclass);


--
-- Name: inventario id_pieza; Type: DEFAULT; Schema: BD; Owner: -
--

ALTER TABLE ONLY "BD".inventario ALTER COLUMN id_pieza SET DEFAULT nextval('"BD".inventario_id_pieza_seq'::regclass);


--
-- Name: vehiculos id_vehiculo; Type: DEFAULT; Schema: BD; Owner: -
--

ALTER TABLE ONLY "BD".vehiculos ALTER COLUMN id_vehiculo SET DEFAULT nextval('"BD".vehiculos_id_vehiculo_seq'::regclass);


--
-- Name: administrador administrador_pkey; Type: CONSTRAINT; Schema: BD; Owner: -
--

ALTER TABLE ONLY "BD".administrador
    ADD CONSTRAINT administrador_pkey PRIMARY KEY (id_admin);


--
-- Name: administrador administrador_usuario_key; Type: CONSTRAINT; Schema: BD; Owner: -
--

ALTER TABLE ONLY "BD".administrador
    ADD CONSTRAINT administrador_usuario_key UNIQUE (usuario);


--
-- Name: citas_inventario citas_inventario_pkey; Type: CONSTRAINT; Schema: BD; Owner: -
--

ALTER TABLE ONLY "BD".citas_inventario
    ADD CONSTRAINT citas_inventario_pkey PRIMARY KEY (id_cita, id_pieza);


--
-- Name: citas citas_pkey; Type: CONSTRAINT; Schema: BD; Owner: -
--

ALTER TABLE ONLY "BD".citas
    ADD CONSTRAINT citas_pkey PRIMARY KEY (id_cita);


--
-- Name: clientes clientes_pkey; Type: CONSTRAINT; Schema: BD; Owner: -
--

ALTER TABLE ONLY "BD".clientes
    ADD CONSTRAINT clientes_pkey PRIMARY KEY (id_cliente);


--
-- Name: inventario inventario_pkey; Type: CONSTRAINT; Schema: BD; Owner: -
--

ALTER TABLE ONLY "BD".inventario
    ADD CONSTRAINT inventario_pkey PRIMARY KEY (id_pieza);


--
-- Name: vehiculos vehiculos_pkey; Type: CONSTRAINT; Schema: BD; Owner: -
--

ALTER TABLE ONLY "BD".vehiculos
    ADD CONSTRAINT vehiculos_pkey PRIMARY KEY (id_vehiculo);


--
-- Name: vehiculos vehiculos_placas_key; Type: CONSTRAINT; Schema: BD; Owner: -
--

ALTER TABLE ONLY "BD".vehiculos
    ADD CONSTRAINT vehiculos_placas_key UNIQUE (placas);


--
-- Name: citas citas_id_vehiculo_fkey; Type: FK CONSTRAINT; Schema: BD; Owner: -
--

ALTER TABLE ONLY "BD".citas
    ADD CONSTRAINT citas_id_vehiculo_fkey FOREIGN KEY (id_vehiculo) REFERENCES "BD".vehiculos(id_vehiculo) ON DELETE CASCADE;


--
-- Name: citas_inventario citas_inventario_id_cita_fkey; Type: FK CONSTRAINT; Schema: BD; Owner: -
--

ALTER TABLE ONLY "BD".citas_inventario
    ADD CONSTRAINT citas_inventario_id_cita_fkey FOREIGN KEY (id_cita) REFERENCES "BD".citas(id_cita) ON DELETE CASCADE;


--
-- Name: citas_inventario citas_inventario_id_pieza_fkey; Type: FK CONSTRAINT; Schema: BD; Owner: -
--

ALTER TABLE ONLY "BD".citas_inventario
    ADD CONSTRAINT citas_inventario_id_pieza_fkey FOREIGN KEY (id_pieza) REFERENCES "BD".inventario(id_pieza);


--
-- Name: vehiculos vehiculos_id_cliente_fkey; Type: FK CONSTRAINT; Schema: BD; Owner: -
--

ALTER TABLE ONLY "BD".vehiculos
    ADD CONSTRAINT vehiculos_id_cliente_fkey FOREIGN KEY (id_cliente) REFERENCES "BD".clientes(id_cliente) ON DELETE CASCADE;


--
-- PostgreSQL database dump complete
--

\unrestrict WH4PndqFztXoscsOnTbfx3AyEbM6t6nWVihxufCvzkthrtSTeZD0HFncBEUxsfw

