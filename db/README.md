# Carpeta `db/`: scripts de la base de datos

Aquí están los scripts para crear la base de datos de Mqueen en otra computadora y para consultarla. La base es PostgreSQL, y todas las tablas viven en el esquema `"BD"` (en mayúsculas). El modelo completo, con sus tablas, relaciones y reglas de negocio, está en [`docs/database.md`](../docs/database.md).

## Archivos y orden de carga

| Orden | Archivo | Equivale en A09 a | Qué hace | ¿Modifica la base? |
|---|---|---|---|---|
| 1 | `mqueen_estructura.sql` | `01_ddl.sql` | Crea el esquema `"BD"` y sus 6 tablas, con llaves, `UNIQUE` y `CHECK`. Sin datos. | Sí: crea todo. Solo en una base **nueva y vacía**. |
| 2 | `02_datos.sql` | `02_datos.sql` | Carga los datos de demostración (inventario, clientes, vehículos y citas). **No** trae la tabla `administrador`. | Sí: inserta filas. Solo después del 1 y una sola vez. |
| 3 | `03_consultas.sql` | `03_consultas.sql` | Consultas de ejemplo (`JOIN` de 3 tablas, `GROUP BY … HAVING`, subconsultas) y la vista `"BD".v_stock_bajo`. | Solo el `CREATE VIEW`, que crea la vista una vez. Lo demás es lectura. |
| 4 | `04_seguridad.sql` | `04_seguridad.sql` | Explica cómo se protege la información y trae consultas para comprobarlo. | No: solo lectura. |

`mqueen_estructura.sql` conserva su nombre porque otros documentos del proyecto lo citan así.

## Cómo cargarlos (PowerShell)

Desde la raíz del repositorio. Cada comando pide la contraseña del usuario `postgres` de **tu** PostgreSQL. Si `createdb` o `psql` no se reconocen, usa la ruta completa: `& "C:\Program Files\PostgreSQL\18\bin\psql.exe" ...`.

**Usa el `psql` de PostgreSQL 18** (o al menos 17.6). `mqueen_estructura.sql` y `02_datos.sql` se generaron con `pg_dump` 18 y empiezan con una línea `\restrict`, que las versiones anteriores de `psql` no entienden. Para ver tu versión: `psql --version`. `02_datos.sql` se carga **siempre después** de `mqueen_estructura.sql`, porque solo trae datos y necesita que las tablas ya existan.

```powershell
createdb -U postgres "Boceto de BD para Mqueen"
psql -U postgres -d "Boceto de BD para Mqueen" -f db\mqueen_estructura.sql
psql -U postgres -d "Boceto de BD para Mqueen" -f db\02_datos.sql
psql -U postgres -d "Boceto de BD para Mqueen" -f db\03_consultas.sql
```

Después hay que **crear al administrador**, porque ningún script trae contraseñas. Primero se prepara el backend (entorno virtual, librerías y `backend/.env`, como dice el `README.md` principal) y luego:

```powershell
cd backend
.venv\Scripts\Activate.ps1
python crear_admin.py
```

`04_seguridad.sql` no hace falta para que el sistema funcione: se abre en DBeaver o pgAdmin para revisar la seguridad.

## Qué no se debe hacer

- No ejecutar `mqueen_estructura.sql` ni `02_datos.sql` sobre una base que ya tiene el esquema `"BD"`: fallaría o duplicaría datos.
- No ejecutar dos veces el `CREATE VIEW` de `03_consultas.sql`: la segunda vez marca "ya existe" (no pasa nada grave, pero es un error).
- No volver a ejecutar los scripts de `docs/sql/`: son el registro histórico de los cambios que se hicieron a la base del equipo y ya se aplicaron.
- No subir respaldos completos (`pg_dump` sin excluir `administrador`): traen el hash de la contraseña del administrador.
