-- =====================================================================
-- Seguridad de la base de datos de Mqueen (Taller Auto Green)
-- =====================================================================
-- Qué es: la explicación de cómo se protege la información del sistema, con
-- consultas de VERIFICACIÓN para comprobarlo. Este archivo NO crea, cambia ni
-- borra nada: todas las consultas son SELECT.
--
-- Cómo se usa: abrir en DBeaver (o pgAdmin) conectado a la base del proyecto y
-- ejecutar cada consulta por separado. Al lado de cada una dice qué debe salir.
--
-- Reglas de negocio citadas: docs/database.md, sección 5.
-- =====================================================================

SET search_path TO "BD";


-- =====================================================================
-- 1. Contraseñas con hash bcrypt (RN-15)
-- =====================================================================
-- La contraseña del administrador nunca se guarda en texto plano. El backend
-- (backend/app/seguridad.py) la convierte con bcrypt antes de guardarla, y al
-- iniciar sesión compara el hash, no la contraseña.
-- Un hash bcrypt mide 60 caracteres y empieza con "$2a$", "$2b$" o "$2y$".
-- El administrador se crea con backend/crear_admin.py, nunca con un INSERT a mano.

-- 1.1 Debe salir 0: ningún administrador con una contraseña que no sea bcrypt.
--     (No se muestra el hash: solo se cuentan los que están mal.)
SELECT COUNT(*) AS contrasenas_sin_bcrypt
FROM administrador
WHERE password_hash !~ '^\$2[aby]\$[0-9]{2}\$'
   OR LENGTH(password_hash) <> 60;


-- =====================================================================
-- 2. Un solo usuario autorizado (RN-13 y RN-14)
-- =====================================================================
-- Solo el administrador del taller inicia sesión; los clientes no tienen cuenta.
-- El nombre de usuario es único (restricción UNIQUE de la tabla administrador).

-- 2.1 Debe salir 1: el administrador del taller.
SELECT COUNT(*) AS administradores
FROM administrador;


-- 2.2 Debe salir una fila con la restricción UNIQUE sobre "usuario".
SELECT con.conname AS restriccion, pg_get_constraintdef(con.oid) AS definicion
FROM pg_constraint con
JOIN pg_class tab ON tab.oid = con.conrelid
JOIN pg_namespace esq ON esq.oid = tab.relnamespace
WHERE esq.nspname = 'BD'
  AND tab.relname = 'administrador'
  AND con.contype = 'u';


-- =====================================================================
-- 3. Consultas parametrizadas (contra inyección de SQL)
-- =====================================================================
-- El backend nunca arma una consulta pegando texto del usuario. Usa el ORM
-- SQLAlchemy, que siempre manda los valores como PARÁMETROS separados del SQL.
-- Por ejemplo, al buscar una refacción, el backend manda algo como:
--
--     SELECT ... FROM "BD".inventario WHERE nombre ILIKE %(nombre_1)s
--     parámetros: {'nombre_1': '%filtro%'}
--
-- Si alguien escribe en el buscador  ' OR 1=1 --  la base lo trata como texto a
-- buscar, no como código: simplemente no encuentra ninguna pieza con ese nombre.
-- Las pruebas automáticas P2-16 y P2-41 (backend/tests/test_inventario.py y
-- test_errores.py) revisan que los caracteres especiales no cambien la consulta.
--
-- PostgreSQL hace lo mismo con PREPARE: el valor llega aparte del SQL.
-- 3.1 Ejemplo (solo lectura): buscar con un texto "peligroso" no devuelve nada.
PREPARE buscar_pieza (text) AS
    SELECT id_pieza, nombre FROM inventario WHERE nombre ILIKE '%' || $1 || '%';
EXECUTE buscar_pieza(''' OR 1=1 --');      -- Debe salir 0 filas
DEALLOCATE buscar_pieza;


-- =====================================================================
-- 4. Integridad de los datos
-- =====================================================================
-- Las restricciones CHECK, UNIQUE y las llaves foráneas impiden datos inválidos
-- aunque alguien se salte la aplicación (RN-01, RN-04, RN-06, RN-12, RN-14).

-- 4.1 Lista de restricciones del esquema "BD", por tabla.
SELECT tab.relname AS tabla,
       con.conname AS restriccion,
       CASE con.contype
           WHEN 'p' THEN 'Llave primaria'
           WHEN 'f' THEN 'Llave foranea'
           WHEN 'u' THEN 'UNIQUE'
           WHEN 'c' THEN 'CHECK'
       END AS tipo,
       pg_get_constraintdef(con.oid) AS definicion
FROM pg_constraint con
JOIN pg_class tab ON tab.oid = con.conrelid
JOIN pg_namespace esq ON esq.oid = tab.relnamespace
WHERE esq.nspname = 'BD'
ORDER BY tab.relname, con.contype, con.conname;


-- 4.2 Deben salir 0 filas: nada fuera de las reglas.
SELECT 'inventario con cantidad o minimo negativo' AS problema, COUNT(*) AS filas
FROM inventario WHERE cantidad < 0 OR stock_minimo < 0
HAVING COUNT(*) > 0
UNION ALL
SELECT 'cita con estado no valido', COUNT(*)
FROM citas WHERE estado NOT IN ('Pendiente', 'En proceso', 'Terminada', 'Cancelada')
HAVING COUNT(*) > 0;


-- =====================================================================
-- 5. Datos personales y bajas
-- =====================================================================
-- De los clientes solo se guarda lo necesario para contactarlos: nombre,
-- teléfono y correo (opcional). No se guardan direcciones ni datos de pago.
-- Los clientes y vehículos no se borran: se dan de BAJA (columna "activo"),
-- para no perder el historial de servicios.

-- 5.1 Clientes activos y dados de baja.
SELECT activo, COUNT(*) AS clientes
FROM clientes
GROUP BY activo;


-- =====================================================================
-- 6. Credenciales y respaldos
-- =====================================================================
-- - Los datos de conexión a la base van en backend/.env, que NO se sube a GitHub
--   (está en .gitignore). En el repositorio solo está backend/.env.example, con
--   valores de ejemplo.
-- - Ningún script de la carpeta db/ trae la tabla administrador con datos: cada
--   instalación crea su propio administrador con backend/crear_admin.py.
-- - Respaldo completo de la base (PowerShell, pide la contraseña de PostgreSQL):
--
--     & "C:\Program Files\PostgreSQL\18\bin\pg_dump.exe" --% -U postgres -d "Boceto de BD para Mqueen" -n "\"BD\"" -F c -f respaldo_mqueen.backup
--
--   El archivo .backup NO se sube a GitHub (tiene el hash del administrador).
--   Se restaura en una base vacía con:
--
--     & "C:\Program Files\PostgreSQL\18\bin\pg_restore.exe" --% -U postgres -d "Boceto de BD para Mqueen" respaldo_mqueen.backup
-- =====================================================================
