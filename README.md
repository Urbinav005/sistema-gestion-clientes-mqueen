
# Sistema de Gestión de Clientes Mqueen

Repositorio del equipo para el proyecto integrador de la asignatura **Proyecto Integrador I (E-PIN1-1)**.

**Grupo:** 4A
**Fecha de creación:** 30 de septiembre de 2026

## El sistema

Sistema web y de escritorio para el **Taller Mecánico Auto Green** que gestiona el inventario de refacciones y lo relaciona con clientes, vehículos y citas de servicio. Solo hay un tipo de usuario: el administrador.

- **Backend:** Python, FastAPI, SQLAlchemy y PostgreSQL. Está en `backend/`.
- **Frontend web:** React con Vite. Está en `frontend/`.
- **Aplicación de escritorio:** Python con PySide6. Está en `escritorio/`. Usa la misma API que la web.
- **Documentación técnica:** en `docs/`.

Qué puede hacer el administrador:

- **Resumen:** ver de un vistazo los vehículos en el taller, las citas de hoy, los clientes y las alertas de inventario.
- **Inventario:** registrar, buscar, editar y eliminar refacciones, con su nivel de stock (Suficiente, Stock bajo o Crítico) y el valor del inventario.
- **Clientes y vehículos:** registrarlos, buscarlos, darlos de baja y consultar el historial de servicios de cada vehículo.
- **Citas:** agendarlas en una agenda por semana, cambiar su estado, registrar las refacciones usadas (se descuentan del inventario) e imprimir el ticket.

## Capturas

| Resumen (web) | Inventario (web) |
|---|---|
| ![Resumen general en la web](docs/interfaz/web-02-resumen.png) | ![Inventario en la web](docs/interfaz/web-03-inventario.png) |
| **Ticket de una cita (web)** | **Resumen (escritorio)** |
| ![Detalle de una cita con su ticket](docs/interfaz/web-07-ticket.png) | ![Resumen en la aplicación de escritorio](docs/interfaz/esc-02-resumen.png) |

Todas las capturas, de la web y del escritorio, están en [`docs/interfaz/`](docs/interfaz/).

## Video

Video de presentación del sistema: el problema del taller, el sistema funcionando y sus resultados.

[Ver el video en Google Drive](https://drive.google.com/drive/folders/1jP8EG-d_Op1VjW-ca72yLi2V9gBfeqxJ?usp=sharing)

## Integrantes y roles

| Integrante | Rol |
|---|---|
| Rodolfo Urbina Avitia | Product Owner / Equipo de desarrollo |
| Luis Francisco Ortega Alvarado | Scrum Master (sprint 1) / Equipo de desarrollo |
| Diego Emmanuel Guzmán Reyes | Equipo de desarrollo |
| Gabriel de Jesús Navar Díaz | Equipo de desarrollo |

## Rotación del Scrum Master

| Sprint | Scrum Master |
|---|---|
| Sprint 0 (diseño) | Gabriel de Jesús Navar Díaz |
| Sprint 1 | Luis Francisco Ortega Alvarado |
| Sprint 2 | Diego Emmanuel Guzmán Reyes |
| Sprint 3 | Gabriel de Jesús Navar Díaz |

## Metodología

Trabajamos con la metodología ágil **Scrum**, organizando el trabajo en sprints y dando seguimiento a las tareas en un tablero Kanban con las columnas: Backlog, Por hacer, En proceso, En revisión y Terminado.

## Herramientas del equipo

- **GitHub:** repositorio del código y los documentos.
- **GitHub Projects:** tablero Kanban.
- **WhatsApp:** comunicación rápida y coordinación diaria.
- **Claude (Anthropic):** asistente de IA para diseño técnico, código, pruebas y documentación. Ver "Declaración de uso de IA".

## Estructura del repositorio

- `/portafolio`: documentos y evidencias de las actividades (por ejemplo, el acta de integración del equipo).
- `/backend`: la API del sistema (`app/`) y sus pruebas automáticas (`tests/`).
- `/frontend`: la aplicación web en React (`src/`): páginas, componentes y llamadas a la API.
- `/escritorio`: la aplicación de escritorio en Python (PySide6), organizada en `modelos/`, `controladores/` y `vistas/` (MVC), con sus pruebas en `tests/`.
- `/db`: los scripts de la base: estructura, datos de demostración, consultas y seguridad. Su orden de carga está en [`db/README.md`](db/README.md).
- `/docs`: documentación técnica.
  - `database.md`: modelo de datos y reglas de negocio (RN-01 a RN-16).
  - `requisitos.md`: requisitos, reglas, casos de uso y su trazabilidad hacia las pruebas.
  - `arquitectura.md`: capas, convenciones de la API y lista de endpoints.
  - `pruebas-manuales.md`: las pruebas a mano de la web y del escritorio, con sus resultados.
  - `diseno/`: diagramas del diseño funcional y el diagrama de clases de la aplicación de escritorio (`diagrama_clases.puml`).
  - `interfaz/`: capturas de pantalla de la web y del escritorio.
  - `sql/`: registro histórico de los cambios que se hicieron a la base del equipo.
- `CONTRIBUTING.md`: convenciones de código, ramas, commits y la Definición de Terminado.

## Acuerdos de trabajo

- Tiempo de respuesta a mensajes del equipo: menos de 2 horas en días hábiles.
- Scrum diario: todos los días a las 8:00 pm (15 minutos).
- Reunión semanal de seguimiento: viernes al terminar clases.

## Instalar el proyecto en otra computadora (Windows, PowerShell)

Estos son los pasos para abrir el proyecto en otra computadora. Al final, cada quien tiene su propia base, su propio `backend/.env` y su propio administrador. No se comparte ninguna contraseña.

### 1. Prerrequisitos

| Programa o librería | Versión | Para qué |
|---|---|---|
| Git | cualquiera reciente | Copiar el repositorio |
| Python | 3.11 o superior (el equipo usa 3.14) | Backend y aplicación de escritorio |
| PostgreSQL | 18 (con `psql`, `createdb` y `pg_dump`) | La base de datos |
| Node.js | 22.12 o superior | La aplicación web |
| Librerías del backend | las de `backend/requirements.txt`: FastAPI, Uvicorn, SQLAlchemy 2, **psycopg 3**, Pydantic 2, python-dotenv, bcrypt, PyJWT, pytest, httpx y ruff | La API |
| Librerías del escritorio | las de `escritorio/requirements.txt`: PySide6-Essentials, pytest, ruff y PyInstaller | La aplicación de escritorio |

- **Conector de la base:** el proyecto usa **PostgreSQL** (autorizado por el profesor) en lugar de MySQL, así que el conector es **psycopg 3**, que se instala con `backend/requirements.txt`. Ocupa el lugar del "MySQL connector".
- Las librerías se instalan en el paso 4, cada parte en su propio entorno virtual.

### 2. Copiar el repositorio

```powershell
cd C:\
git clone https://github.com/Urbinav005/sistema-gestion-clientes-mqueen.git mqueen
cd mqueen
git checkout development
```

Para subir cambios hay que ser colaborador del repositorio. Pídele acceso al dueño del repo.

### 3. Crear la base de datos

Los scripts están en `db/` y su explicación completa en [`db/README.md`](db/README.md). Cada comando pide la contraseña del usuario `postgres` de **tu** PostgreSQL.

**Usa el `psql` de PostgreSQL 18.** Los scripts se generaron con `pg_dump` 18 y empiezan con una línea `\restrict` que las versiones anteriores de `psql` no entienden. Para no depender del `PATH`, los comandos usan la ruta completa. Desde la raíz del repositorio:

```powershell
$pg = "C:\Program Files\PostgreSQL\18\bin"
& "$pg\createdb.exe" -U postgres "Boceto de BD para Mqueen"
& "$pg\psql.exe" -U postgres -d "Boceto de BD para Mqueen" -f db\mqueen_estructura.sql
& "$pg\psql.exe" -U postgres -d "Boceto de BD para Mqueen" -f db\02_datos.sql
```

- `mqueen_estructura.sql` crea el esquema `"BD"` con sus 6 tablas, llaves y reglas `CHECK`, sin datos.
- `02_datos.sql` carga los **datos de demostración**: 50 clientes, 54 vehículos, 35 citas y 36 refacciones, todos ficticios. Va **siempre después** de la estructura.
- Si prefieres una base **vacía**, no cargues `02_datos.sql`.
- Ninguno de los dos se ejecuta sobre una base que ya tiene el esquema `"BD"`: fallaría o duplicaría datos.

Ningún script trae administrador ni contraseñas, así que **enseguida hay que crear al administrador**; sin él no se puede iniciar sesión. Para eso, primero prepara el backend como dice "Cómo levantar el backend" (entorno virtual, `pip install -r requirements.txt` y `backend/.env`) y después:

```powershell
cd backend
.venv\Scripts\Activate.ps1
python crear_admin.py           # pide nombre, usuario y contraseña (mínimo 8 caracteres)
```

El orden completo queda así: cargar la estructura y los datos → preparar `backend/` (entorno virtual, librerías y `.env`) → `crear_admin.py` → arrancar la API → abrir la web o el escritorio.

> El aviso del final ("no vuelvas a ejecutar los scripts de `docs/sql/`") se refiere a `docs/sql/`, **no** a `db/`: los scripts de `db/` son para crear una base **nueva**.

### 4. Levantar y probar todo

1. **Backend:** sigue "Cómo levantar el backend" (más abajo).
   - Copia `.env.example` a `.env` y pon **tu** contraseña de PostgreSQL y **tu propia** `JWT_SECRETO`. El `.env` de otra persona no se copia.
   - Si no lo hiciste en el paso 3, crea tu administrador con `python crear_admin.py`.
2. **Web:** sigue "Cómo levantar el frontend".
3. **Escritorio:** sigue "Cómo usar la aplicación de escritorio".
4. **Pruebas:** sigue "Pruebas". Las del backend y las del escritorio deben pasar todas.

## Cómo levantar el backend (Windows, PowerShell)

Requisitos:

- Python 3.11 o superior.
- PostgreSQL local con la base `Boceto de BD para Mqueen` ya cargada (tablas en el esquema `"BD"`).

```powershell
cd backend
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env      # después abre .env y llénalo (ver abajo)
uvicorn app.main:app --reload
```

### Llenar `backend/.env`

`.env` guarda los datos privados de cada computadora y **nunca** se sube al repositorio.

1. Pon la contraseña de tu PostgreSQL en `DB_PASSWORD`.
2. Genera una clave para firmar las sesiones y ponla en `JWT_SECRETO`. Cada quien genera la suya:

   ```powershell
   python -c "import secrets; print(secrets.token_urlsafe(48))"
   ```

   Copia el texto completo (puede empezar o terminar con `-` o `_`) y pégalo entre comillas: `JWT_SECRETO="..."`. Debe tener al menos 32 caracteres; si falta, la API no arranca.
3. `JWT_MINUTOS` es opcional: cuántos minutos dura una sesión (por defecto 480, es decir, 8 horas).

### Crear al administrador

La API solo la usa el administrador, que se registra con un script. Con el entorno virtual activado, desde `backend/`:

```powershell
python crear_admin.py
```

Pide el nombre, el usuario y la contraseña (dos veces). La contraseña no se ve al escribirla, pero sí se está escribiendo. Debe tener al menos 8 caracteres. Se guarda como un hash bcrypt, nunca en texto plano. Si el usuario ya existe, el script le cambia el nombre y la contraseña; así también se recupera una contraseña olvidada.

### Comprobar que funciona

- http://localhost:8000/api/salud debe mostrar `{"bd":"ok","piezas":<n>}`. Esta ruta no pide sesión.
- http://localhost:8000/docs muestra la documentación interactiva de la API.
- Las demás rutas piden sesión. En `/docs`:
  1. `POST /api/auth/login` con el usuario y la contraseña del administrador. Copia el `token` de la respuesta.
  2. Botón **Authorize** (arriba a la derecha), pega el token y acepta.
  3. Ya puedes probar las demás rutas. Sin token responden `401`.

## Cómo levantar el frontend (Windows, PowerShell)

Requisitos:

- Node.js 22.12 o superior (incluye `npm`).
- El backend encendido en http://localhost:8000 y el administrador ya creado.

En otra terminal, desde la raíz del repositorio:

```powershell
cd frontend
npm install          # solo la primera vez
npm run dev
```

Abre http://localhost:5173 e inicia sesión con el usuario y la contraseña del administrador.

- La aplicación siempre usa el puerto **5173**: es el único que la API autoriza (CORS). Si está ocupado, `npm run dev` se detiene con un error en vez de usar otro puerto.
- La sesión se guarda solo en la pestaña actual: aguanta recargar la página, pero al cerrar la pestaña o el navegador hay que volver a iniciar sesión.
- Están listas todas las pantallas: acceso, resumen general (la pantalla de inicio), clientes, vehículos (con su historial), agenda de citas (con el detalle y el ticket de cada cita) e inventario.
- Otros comandos: `npm run build` (genera la versión final en `frontend/dist/`) y `npm run lint` (revisa el código).

## Cómo usar la aplicación de escritorio (Windows, PowerShell)

Es otra forma de usar el sistema, escrita en Python con PySide6. Habla con la misma API que la web, así que los datos y los mensajes de error son los mismos.

Requisitos:

- Python 3.11 o superior.
- El backend encendido en http://localhost:8000 y el administrador ya creado.

La aplicación tiene su propio entorno virtual, separado del backend. En otra terminal, desde la raíz del repositorio:

```powershell
cd escritorio
python -m venv .venv                 # solo la primera vez
.venv\Scripts\Activate.ps1
pip install -r requirements.txt      # solo la primera vez
python main.py
```

- Se abre la ventana de acceso; se entra con el usuario y la contraseña del administrador.
- Están listas todas las pantallas, igual que en la web: resumen general (la pantalla de inicio), clientes, vehículos (con su historial), agenda de citas (con el detalle, las refacciones usadas y la impresión del ticket) e inventario. Los formularios y el detalle de cada cita se abren en ventanas de diálogo.
- Para guardar un ticket como PDF, en "Imprimir ticket" elige la impresora "Microsoft Print to PDF".
- La sesión vive solo mientras la aplicación está abierta: al cerrarla hay que volver a iniciar sesión.
- Si la API corre en otra dirección, se indica con la variable de entorno `MQUEEN_API` (por ejemplo `$env:MQUEEN_API = "http://localhost:8000/api"`).

### Generar el ejecutable (`Mqueen.exe`)

El ejecutable abre la aplicación de escritorio con doble clic, sin instalar Python. Se genera con PyInstaller, que junta Python, PySide6 y el código en un solo archivo. Desde `escritorio/`, con su entorno virtual activado:

```powershell
python -m PyInstaller --noconfirm --clean --onefile --windowed --name Mqueen --specpath build --runtime-hook empaquetado\salida_sin_consola.py main.py
```

- El archivo queda en `escritorio\dist\Mqueen.exe` (unos 37 MB). Las carpetas `build/` y `dist/` no se suben al repositorio.
- El ejecutable es solo la aplicación de escritorio: el backend y PostgreSQL deben estar encendidos, igual que con `python main.py`. Si el backend está apagado, la aplicación lo avisa y no se cierra.
- `empaquetado/salida_sin_consola.py` se ejecuta al abrir el `.exe`. Como el ejecutable no tiene consola, manda los mensajes de error a `%TEMP%\Mqueen_errores.txt`, para que la red de seguridad siga funcionando y los errores se puedan revisar.
- La primera vez que se abre, Windows puede mostrar "Windows protegió su PC" porque el archivo no está firmado. Se elige "Más información" y después "Ejecutar de todas formas".

## Pruebas

Desde `backend/`, con el entorno virtual activado:

```powershell
pytest
```

Las pruebas usan la base local, pero corren dentro de una transacción que se deshace: no dejan datos guardados.

Desde `escritorio/`, con su entorno virtual activado:

```powershell
pytest
```

Estas pruebas no abren ventanas ni usan la red: revisan el acceso a la API (con respuestas simuladas), los modelos (encapsulamiento, herencia y polimorfismo), los controladores, las validaciones y los formatos.

| Qué se prueba | Cuántas | Cómo |
|---|---|---|
| Backend (API y reglas de negocio) | 137 | `pytest` en `backend/` |
| Aplicación de escritorio | 42 | `pytest` en `escritorio/` |
| Web, a mano | 44 | [`docs/pruebas-manuales.md`](docs/pruebas-manuales.md) (PM-01 a PM-44) |
| Escritorio, a mano | 12 | [`docs/pruebas-manuales.md`](docs/pruebas-manuales.md) (EM-01 a EM-12) |

Resultado de la última ejecución: pasaron todas, las 179 automáticas y las 56 manuales.

Revisión del estilo del código:

- **Python:** `ruff check .` desde `backend/` o `escritorio/`, con su entorno virtual activado.
- **Web:** `npm run lint` desde `frontend/`.

## Documentación

| Documento | Qué tiene |
|---|---|
| [`docs/requisitos.md`](docs/requisitos.md) | Requisitos, reglas de negocio, casos de uso y qué pruebas cubren cada uno |
| [`docs/database.md`](docs/database.md) | Modelo de datos y reglas de negocio RN-01 a RN-16 |
| [`docs/arquitectura.md`](docs/arquitectura.md) | Capas del sistema, convenciones y lista de endpoints de la API |
| [`docs/pruebas-manuales.md`](docs/pruebas-manuales.md) | Pruebas a mano de la web y del escritorio |
| [`db/README.md`](db/README.md) | Scripts de la base: estructura, datos, consultas y seguridad |
| [`docs/diseno/`](docs/diseno/) | Casos de uso, diagrama de clases y mockups |
| [`docs/interfaz/`](docs/interfaz/) | Capturas de pantalla |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | Cómo contribuir: convenciones, ramas, commits y Definición de Terminado |
| [`portafolio/`](portafolio/) | Documentos de las actividades del curso |

## Mejoras futuras

Cosas que quedaron fuera del alcance de esta versión y que serían el siguiente paso:

- **Registro de entradas de inventario:** hoy se reabastece editando la cantidad de la refacción. Un registro de entradas guardaría la fecha, el proveedor y cuántas piezas llegaron.
- **Baja lógica en inventario:** hoy una refacción que nunca se usó se elimina de verdad. Con baja lógica, como en clientes y vehículos, se podría ocultar sin borrarla.
- **Límite de intentos de inicio de sesión:** bloquear por unos minutos después de varias contraseñas equivocadas.
- **Vista de celular:** la web está hecha para pantallas de computadora; en un celular algunas tablas no caben.
- **Aviso de `httpx` en las pruebas:** `pytest` termina con un aviso (`StarletteDeprecationWarning`) porque el `TestClient` de las pruebas usa `httpx` y la librería recomienda cambiarlo por `httpx2`. No afecta los resultados; el cambio de librería se dejó para no mover dependencias al final del proyecto.

## Licencia y créditos

El código se publica con la licencia **MIT**: cualquiera puede usarlo, copiarlo y modificarlo, siempre que conserve el aviso de derechos del equipo. El texto completo está en el archivo `LICENSE`.

Hecho por el **equipo Mqueen** (grupo 4A) para el Proyecto Integrador I de la Universidad Tecnológica de Durango, para el Taller Mecánico Auto Green:

- Rodolfo Urbina Avitia
- Luis Francisco Ortega Alvarado
- Diego Emmanuel Guzmán Reyes
- Gabriel de Jesús Navar Díaz

## Declaración de uso de IA

**Herramienta:** Claude (Anthropic), usado a través de Claude Code en Visual Studio Code.

**Para qué se usó:**

- **Diseño técnico:** proponer cómo dividir el desarrollo en fases (backend, web, escritorio y cierre), qué archivos, rutas de la API y pruebas tendría cada una, y revisar el código de cada fase contra ese diseño y las reglas de negocio (RN-01 a RN-16).
- **Código:** escribir el backend (FastAPI y SQLAlchemy), la aplicación web (React con Vite) y la aplicación de escritorio (PySide6, con MVC, herencia, polimorfismo y encapsulamiento), siguiendo los requisitos y las decisiones del equipo.
- **Pruebas automáticas:** escribir las pruebas con `pytest` (137 del backend y 42 del escritorio).
- **Documentación técnica:** borradores del `README.md`, la guía de instalación, `docs/arquitectura.md`, `docs/requisitos.md`, `docs/pruebas-manuales.md`, `CONTRIBUTING.md`, los scripts de `db/` y el diagrama de clases.
- **Divulgación:** diseño visual del cartel y de la presentación, y las gráficas de resultados, siempre con los datos que obtuvo el equipo.

**Lo que hizo el equipo:**

- Definió el problema con el taller, los requisitos, las historias de usuario, las reglas de negocio y los mockups de las pantallas.
- Aprobó cada diseño antes de programarlo y cada fase después de probarla en su propia computadora; los pull requests los revisó un compañero.
- Corrió las 56 pruebas manuales y la validación con la encargada del taller (cuestionario SUS), y registró los resultados reales.
- Estudió el código para poder explicarlo y modificarlo en vivo, con una guía de estudio y ejercicios.

**Lo que no se hizo con IA:** los resultados de las pruebas manuales, la validación con el taller, las reflexiones y las conclusiones son del equipo, con datos reales.

## Problemas comunes

- **PowerShell no deja ejecutar `Activate.ps1`:** ejecuta una vez `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`.
- **El frontend dice "No se pudo conectar con el servidor":** el backend está apagado o no corre en el puerto 8000. Enciéndelo con `uvicorn app.main:app --reload`.
- **El backend sigue respondiendo después de cerrar su terminal:** con `--reload`, `uvicorn` deja un proceso hijo vivo si la terminal se cierra con el bote de basura. Apágalo siempre con **Ctrl + C** dentro de su terminal.
- **`/api/salud` responde 503:** PostgreSQL está apagado o algún dato de `backend/.env` está mal. El error real aparece en la consola de `uvicorn`.
- **`RuntimeError: Falta la variable JWT_SECRETO`:** falta la clave de sesiones en `backend/.env` o tiene menos de 32 caracteres. Ver "Llenar `backend/.env`".
- **`DLL load failed ... An Application Control policy has blocked this file` al arrancar o al correr `pytest`:** el **Smart App Control** de Windows 11 está bloqueando la librería de `psycopg` o la de `bcrypt`, que no vienen firmadas. Al equipo le funcionó apagarlo en *Seguridad de Windows → Control de aplicaciones y navegador → Smart App Control*. Es una protección de Windows: apagarla es decisión de cada quien, y en algunas versiones de Windows no se puede volver a encender sin restablecer el equipo.

## Aviso

**No** vuelvas a ejecutar los scripts de `docs/sql/`: ya se corrieron una vez y duplican registros en la base.
