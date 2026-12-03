# Arquitectura · Mqueen

## 1. Vista general

```
┌──────────────────────┐
│  React (Vite)        │──┐
│  localhost:5173      │  │  HTTP + JSON    ┌───────────────────────────┐   SQL    ┌────────────────────┐
└──────────────────────┘  ├───────────────> │  FastAPI                  │ ───────> │  PostgreSQL        │
┌──────────────────────┐  │ <────────────── │  localhost:8000/api       │ <─────── │  esquema "BD"      │
│  PySide6 (escritorio)│──┘                 └───────────────────────────┘          └────────────────────┘
└──────────────────────┘
```

Son tres capas simples:
1. Los **clientes** (la web en React y la aplicación de escritorio en PySide6) solo muestran datos y llaman a la misma API. No tienen reglas de negocio importantes; a lo mucho validaciones rápidas de formulario. Ninguno se conecta a la base directamente.
2. El **backend** es donde viven las reglas de negocio (RN-xx). Recibe JSON, valida con Pydantic, aplica las reglas y usa SQLAlchemy.
3. La **base de datos** guarda los datos y aplica algunas restricciones (CHECK, FK, UNIQUE).

## 2. Backend por dentro

```
petición → routers/<recurso>.py → (validación Pydantic) → lógica en la misma función → models.py (SQLAlchemy) → BD
```

- **`main.py`**: crea la app, configura CORS y registra los routers bajo el prefijo `/api`.
- **`db.py`**: lee de `.env` las variables `DB_USUARIO`, `DB_PASSWORD`, `DB_HOST`, `DB_PUERTO` y `DB_NOMBRE`, arma la URL con `URL.create` (el nombre de la base tiene espacios), crea el `engine` y define la función `get_db()` que da una sesión por petición.
- **`errores.py`**: la excepción `ErrorApi` y los manejadores que dan a todos los errores el mismo formato (ver sección 3).
- **`seguridad.py`** (desde la fase 4): contraseñas con bcrypt, tokens JWT y la dependencia `admin_actual` que protege las rutas.
- **`utiles.py`** (desde la fase 3): funciones que comparten los routers, como `quitar_acentos` y `obtener_o_404`.
- **`models.py`**: un modelo por tabla. Todas usan `__table_args__ = {"schema": "BD"}`.
- **`schemas.py`**: modelos Pydantic `XCrear`, `XActualizar` y `XSalida` para cada recurso.
- **`routers/`**: un archivo por recurso. Mientras una función no crezca mucho, la lógica va ahí mismo. Si crece, se extrae a una función auxiliar en el mismo archivo.

## 3. Convenciones de la API

- Todas las rutas empiezan con `/api`.
- Rutas en plural y en español: `/api/inventario`, `/api/clientes`, `/api/vehiculos`, `/api/citas`.
- Éxitos: `200` para consultas y ediciones, `201` al crear y `204` (sin cuerpo) al borrar.
- **Formato único de error** (desde la fase 2). Toda respuesta de error es un JSON así:
  `{"detail": "mensaje en español para el usuario", "errores": [{"campo": "...", "mensaje": "..."}]}`.
  `detail` siempre es texto. `errores` marca los campos con problema y va vacía si el error no es de un campo. Nunca se devuelve texto plano, inglés ni detalles técnicos.
- Los routers lanzan `ErrorApi(status_code, mensaje, errores)`, definida en `app/errores.py`, que también registra los manejadores de toda la API. Códigos:
  - `400`: regla de negocio violada o dato fuera de rango (por ejemplo, "Stock insuficiente"). Se reportan todos los problemas a la vez.
  - `404`: el recurso o la ruta no existe.
  - `409`: conflicto (por ejemplo, borrar una pieza que tiene historial, o un nombre repetido).
  - `422`: tipo de dato equivocado (texto donde va un número, campo faltante). Lo detecta FastAPI y `errores.py` lo traduce.
  - `401`: sin sesión, o con una sesión vencida o no válida. También el login con usuario o contraseña incorrectos.
  - `503`: la base de datos no responde.
  - `500`: error no previsto. Mensaje genérico; el detalle solo va a la consola del servidor.
- Los textos que escribe el usuario (nombres y descripciones de piezas, nombres de clientes, marcas, modelos, placas y motivos de citas) se guardan **sin acentos** y conservan la `ñ`. Las búsquedas también quitan los acentos, así que "bujía" y "bujia" encuentran lo mismo. Las placas van además en mayúsculas.
- **Inicio de sesión** (desde la fase 4): `POST /api/auth/login` devuelve un token JWT. Todas las rutas, menos `/api/salud`, `/api/auth/login` y la documentación, exigen la cabecera `Authorization: Bearer <token>`. Las contraseñas se guardan con bcrypt. El administrador se registra con el script `backend/crear_admin.py`.
- **Baja lógica** (desde la fase 3): la API nunca borra clientes ni vehículos; los marca con `activo = false`. Las listas solo muestran activos, salvo con `?incluir_inactivos=true`. Las citas no se borran: se cancelan.
- El dinero se serializa como **texto con 2 decimales** (por ejemplo `"95.00"`), que es como Pydantic convierte un `Decimal` a JSON. Así no interviene ningún `float`. El frontend lo convierte con `Number(...)` al mostrarlo.

## 4. Endpoints planeados

| Método | Ruta | Fase | Reglas |
|---|---|---|---|
| GET | `/api/salud` | 0 | — |
| GET | `/api/inventario` (`?buscar=`, `?stock_bajo=`, `?estado_stock=`) | 1–2, 5 | RN-02, RN-16 |
| GET | `/api/inventario/resumen` | 2, 5 | RN-02, RN-05, RN-16 |
| GET/POST/PUT/DELETE | `/api/inventario/{id}` | 2 | RN-01, RN-03, RN-04 |
| GET/POST | `/api/clientes` (`?buscar=`, `?incluir_inactivos=`) | 3 | — |
| GET/PUT/DELETE | `/api/clientes/{id}` (`DELETE` = baja lógica) | 3 | — |
| POST | `/api/clientes/{id}/reactivar` | 3 | — |
| GET/POST | `/api/vehiculos` (`?buscar=` por placas, marca, modelo o nombre del cliente; `?id_cliente=`, `?incluir_inactivos=`) | 3, 6 | RN-12 |
| GET/PUT/DELETE | `/api/vehiculos/{id}` (`DELETE` = baja lógica) | 3 | RN-12 |
| POST | `/api/vehiculos/{id}/reactivar` | 3 | — |
| GET | `/api/vehiculos/{id}/historial` | 3 | RN-09 |
| GET/POST | `/api/citas` (`?estado=`, `?fecha=`, `?id_vehiculo=`) | 3 | RN-06, RN-12 |
| GET/PUT | `/api/citas/{id}` (sin `DELETE`: las citas se cancelan) | 3 | RN-11 |
| PUT | `/api/citas/{id}/estado` | 3 | RN-06, RN-10, RN-11 |
| POST | `/api/citas/{id}/piezas` | 3 | RN-01, RN-02, RN-07, RN-08, RN-11 |
| DELETE | `/api/citas/{id}/piezas/{id_pieza}` | 3 | RN-07, RN-11 |
| GET | `/api/citas/{id}/ticket` | 3 | RN-09 |
| POST | `/api/auth/login` | 4 | RN-13, RN-14, RN-15 |
| GET | `/api/auth/yo` | 4 | RN-13 |
| GET | `/api/resumen` | 6.5 | RN-02, RN-06, RN-16 |

Cada pieza incluye el campo `estado_stock` (`suficiente`, `bajo` o `critico`), calculado en el backend con RN-16, y `/api/inventario/resumen` da el conteo de cada nivel. La tabla y las tarjetas del frontend usan ese mismo campo. `GET /api/resumen` alimenta la pantalla de resumen general (la de inicio): vehículos en taller, citas de hoy, clientes registrados, stock bajo y crítico, las próximas citas de hoy y hasta 5 alertas de inventario. Es de solo lectura y exige sesión; la condición de "crítico" se reutiliza de `inventario.py`.

## 5. Frontend

- `src/api.js` concentra **todas** las llamadas `fetch`. Así, si cambia la URL del backend, se cambia en un solo lugar. También agrega la cabecera `Authorization` con el token de la sesión.
- `src/pages/`: una página por pantalla (Login, Inventario, FormularioRefaccion, Clientes, Citas…).
- `src/components/`: piezas que se reutilizan (BarraLateral, TarjetaResumen, Etiqueta…).
- **Mockups:** las pantallas siguen los mockups de Figma de `docs/diseno/mockups/` (01 a 08), con los ajustes de su `README.md`. Si el mockup muestra un dato que el sistema no guarda, se ajusta la pantalla, no la base.
- **Estilo visual** (el de Figma; reemplaza al verde que se había planeado): marca "Taller Auto Green" con logo "AG" y el texto "Sistema administrativo", barra lateral azul oscuro `#172130`, acento naranja `#F56329`, fondo `#F5F7FA`, tarjetas blancas y fuente Inter. Los botones principales y los enlaces usan un naranja más oscuro, `#C2410C`, para que el texto tenga buen contraste (5.18:1 con blanco); el logo y las marcas que no son texto conservan `#F56329`.
- **Sesión:** el token se guarda en `sessionStorage`: aguanta recargar la página y se pierde al cerrar la pestaña. Sin token, la única pantalla visible es el login. Si el backend responde `401`, el frontend borra el token y regresa al login.
- **Orden de construcción:**

  | Fase | Pantallas |
  |---|---|
  | 5 | Layout con barra lateral, login (01), inventario (08) y alta y edición de refacción |
  | 6 | Clientes (03, 04), vehículos (07 y su registro) y citas (05, 06 y detalle / ticket) |
  | 6.5 | Resumen general (02) |

## 6. Aplicación de escritorio

Está en `escritorio/`, con su propio entorno virtual (`escritorio/.venv`) y sus dependencias en `escritorio/requirements.txt`: `PySide6-Essentials` (Qt para Python, solo los módulos básicos) y `pytest`. Las peticiones HTTP se hacen con `urllib` de la biblioteca estándar.

Se organiza en **MVC** estricto con clases: la Vista solo habla con el Controlador, y el Controlador con el Modelo (Vista → Controlador → Modelo). El diagrama de clases está en `docs/diseno/diagrama_clases.puml`.

| Capa | Carpeta | Qué contiene |
|---|---|---|
| Modelo | `modelos/` | **Entidades** que heredan de la clase abstracta `Entidad` (`Pieza`, `ClienteCorto` → `Cliente`, `VehiculoCorto` → `Vehiculo` y `Cita`), más `Ticket`, `RenglonTicket`, `ResumenGeneral`, `ResumenInventario` y `Administrador`, de solo lectura. Tienen **encapsulamiento**: atributos privados, getters (`@property`) y setters que validan reglas (RN-03, RN-04, RN-06 y la fecha en hora local); los ids y lo que calcula el backend no tienen setter. RN-16 vive en `Pieza.calcular_estado_stock`. **`acceso_datos.py`** tiene `ClienteApi`, la única clase que habla con la API (el token de la sesión y los errores como `ErrorApi`); la conexión física a PostgreSQL está en `backend/app/db.py` (SQLAlchemy + psycopg 3). El dinero va como `Decimal` y las fechas como `datetime` sin zona. |
| Controlador | `controladores/` | `ControladorBase` (con `ejecutar()`, que atrapa `ErrorApi`, `ValueError` y cualquier otro error y devuelve un `Resultado`) y **seis controladores**, uno por módulo: `ControladorLogin`, `ControladorInventario`, `ControladorClientes`, `ControladorVehiculos`, `ControladorCitas` y `ControladorResumen`. `Controladores` los crea con el mismo `ClienteApi` y es la única instancia que reciben las ventanas. `validaciones.py` hace las revisiones rápidas de los formularios y `fechas.py` arma las fechas para la API (hora local, sin zona). |
| Vista | `vistas/` | **Solo la interfaz**: ventanas, pantallas, diálogos y componentes de PySide6, y la hoja de estilos con los mismos colores de la web. Mandan los textos de los campos a un controlador y muestran el `Resultado`. No importan modelos, no conocen `ClienteApi` ni las validaciones. |

- **Mismas reglas:** no repite reglas de negocio. Los niveles de stock (RN-16), los conteos y los errores vienen de la API; los textos de las validaciones rápidas son los mismos de la web.
- **Sesión:** el token vive solo en memoria. Si la API responde `401` fuera del login, se borra la sesión y se regresa a la ventana de acceso con el aviso.
- **Base de datos y conector:** el proyecto usa PostgreSQL (autorizado por el profesor) en lugar de MySQL, así que el conector es **psycopg 3**, en el backend. El escritorio no se conecta a la base: llega a los datos por la API.
- **Errores:** ningún error cierra la aplicación. `ControladorBase.ejecutar()` convierte cualquier falla en un mensaje para el usuario, y `main.py` agrega una red de seguridad (`sys.excepthook`) que avisa y deja la aplicación abierta.
- **Pruebas:** las del acceso a la API reciben una función `enviar` falsa en lugar de la red, y las de los controladores usan un acceso a datos falso, así que no necesitan el backend encendido. También prueban el encapsulamiento, la herencia y el polimorfismo de los modelos.
- **Pantallas** (las mismas de la web): acceso, resumen general (la de inicio), clientes, vehículos, agenda de citas e inventario. Los formularios (refacción, cliente, vehículo y cita), el detalle de cada cita con su ticket y el historial de un vehículo se abren como ventanas de diálogo. El ticket se imprime con `QtPrintSupport` (incluido en `PySide6-Essentials`); con "Microsoft Print to PDF" se guarda como PDF.
- **Fechas:** se mandan pegando textos (`fecha + "T" + hora + ":00"`), en hora local y sin zona; la semana de la agenda se calcula con `date` de Python.
- **Navegación:** las pantallas avisan con señales de Qt (por ejemplo, del Resumen a la agenda, o de un cliente a sus vehículos) y la ventana principal cambia de opción en el menú.
- **Accesibilidad:** botones principales y enlaces con el naranja `#C2410C` (contraste 5.18:1 con blanco), igual que en la web. El logo conserva `#F56329`.

### Herencia y polimorfismo

Las clases se marcan en el código con los comentarios `# HERENCIA` y `# POLIMORFISMO`.

| Jerarquía | Clases hijas | Métodos que sobrescriben | Archivo |
|---|---|---|---|
| `Entidad` (clase abstracta, `ABC`) | `Pieza`, `ClienteCorto` → `Cliente`, `VehiculoCorto` → `Vehiculo` y `Cita` | `desde_json()`, `a_diccionario()` y `describir()`. `Cliente` y `Vehiculo` vuelven a sobrescribir lo de su padre "corto" (herencia de varios niveles) | `modelos/entidad.py` y un archivo por entidad en `modelos/` |
| `ControladorBase` | `ControladorLogin`, `ControladorInventario`, `ControladorClientes`, `ControladorVehiculos`, `ControladorCitas` y `ControladorResumen` | Heredan `ejecutar()` (llama al Modelo y atrapa `ErrorApi`, `ValueError` y cualquier otro error), `error_de_formulario()` y `texto_de()`, que usa el `describir()` polimórfico de cualquier `Entidad`. `ControladorLogin` maneja su propio 401 (en el login no es sesión vencida, sino credenciales incorrectas) | `controladores/controlador_base.py` y un `controlador_*.py` por módulo |
| `DialogoBase` (hereda de `QDialog`) | `DialogoCita`, `DialogoCliente` y `DialogoVehiculo` | `guardar()`: en `DialogoBase` lanza `NotImplementedError` y el botón principal siempre llama a `self.guardar()`, así que cada formulario guarda a su manera | `vistas/componentes.py` y `vistas/dialogo_*.py` |

- `Entidad` no se puede instanciar: tiene métodos abstractos. Guarda el `id` como atributo privado, solo con getter.
- `str(entidad)` llama a `describir()`, y cada hija responde con su propio texto: `Filtro de aceite (12 piezas)`, `ABC-123 · Nissan Versa 2018 (de Ramon Perez)`, `Cita #12 · 5 dic 2026 19:30 · Pendiente`.
- `pieza.descripcion` es un dato de la pieza (la columna `inventario.descripcion`); el método polimórfico se llama `describir()` para no chocar con él.

## 7. Lo que NO se usa (a propósito)

Docker, Redux, TypeScript, Alembic, microservicios ni librerías de componentes pesadas. Se podrían agregar después si el equipo lo decide, y con aprobación.
