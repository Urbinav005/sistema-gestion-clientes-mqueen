# Requisitos · Mqueen

> Los requisitos se validaron contra la planeación de A05 y los casos de uso de A08. Las diferencias están en la sección 5, "Relación con A05".
>
> Este archivo es la **matriz de trazabilidad** del proyecto: cada requisito funcional dice en qué pantalla se usa y qué pruebas lo cubren, cada regla de negocio dice dónde se cumple y con qué pruebas, y cada caso de uso dice qué requisito lo resuelve.

**Cómo leer la columna Pruebas:**

- `P0-1` a `P65-08`: pruebas automáticas del backend (`backend/tests/`, 137 en total). El número sale del nombre de la función; por ejemplo, `P2-24` es `test_p2_24_no_eliminar_pieza_usada_en_citas`.
- `PM-01` a `PM-44`: pruebas manuales de la web (`docs/pruebas-manuales.md`).
- `EM-01` a `EM-12`: pruebas manuales de la aplicación de escritorio (mismo archivo). La aplicación de escritorio tiene además 42 pruebas automáticas en `escritorio/tests/`.

---

## 1. Requisitos funcionales

| ID | Requisito | Reglas | Pantalla (web · escritorio) | Pruebas | Fase | Estado |
|---|---|---|---|---|---|---|
| RF-01 | Registrar una refacción (nombre, descripción, cantidad, stock mínimo, precio) | RN-03, RN-04 | Inventario → "Nueva refacción" · Inventario → diálogo de refacción | P2-01, P2-04 a P2-12, P2-27, P2-28, P2-38 · PM-08 a PM-13 · EM-02, EM-03 | 2 | Listo |
| RF-02 | Consultar, buscar y filtrar el inventario | RN-02 | Inventario (búsqueda y filtro de nivel) · Inventario | P1-1, P2-02, P2-03, P2-14 a P2-17, P2-29, P5-07, P5-08 · PM-14, PM-15 | 1–2 | Listo |
| RF-03 | Editar y eliminar refacciones | RN-01, RN-04 | Inventario → "Editar" / "Eliminar" · Inventario | P2-19 a P2-25 · PM-16, PM-17 · EM-03, EM-04 | 2 | Listo |
| RF-04 | Ver alertas de stock bajo y su nivel (Crítico, Stock bajo o Suficiente) | RN-02, RN-16 | Inventario (etiquetas y tarjetas) y Resumen · Inventario y Resumen | P2-13, P2-14, P5-01 a P5-08 · PM-08, PM-15, PM-16 · EM-03 | 2, 5 | Listo |
| RF-05 | Ver el resumen del inventario (totales y valor) | RN-05 | Inventario (tarjetas de arriba) · Inventario | P2-18, P5-05, P5-06 · PM-15 | 2 | Listo |
| RF-06 | Registrar y consultar clientes | — | Clientes · Clientes | P1-3, P3-01 a P3-10, P6-01, P6-02 · PM-18 a PM-21 · EM-05, EM-06 | 3 | Listo |
| RF-07 | Registrar vehículos ligados a un cliente | RN-12 | Vehículos y Clientes → "Agregar vehículo" · Vehículos | P3-11 a P3-18, P3-44, P6-03 a P6-07 · PM-22 a PM-25 · EM-07 | 3 | Listo |
| RF-08 | Agendar citas y cambiar su estado | RN-06, RN-10, RN-11 | Citas (agenda por semana) y Detalle de cita · Citas | P1-4, P3-20 a P3-26, P3-37, P3-38, P3-41, P3-43, P3-45 · PM-27 a PM-31, PM-38, PM-39 · EM-09, EM-11 | 3 | Listo |
| RF-09 | Registrar las refacciones usadas en una cita y descontarlas del stock | RN-01, RN-07, RN-08 | Detalle de cita → "Refacciones usadas" · Detalle de cita | P3-27 a P3-36 · PM-32 a PM-36, PM-41, PM-42 · EM-09, EM-10 | 3 | Listo |
| RF-10 | Generar el ticket o nota de servicio con su total | RN-09 | Detalle de cita → "Imprimir ticket" · Detalle de cita (total) | P3-39, P3-40 · PM-32, PM-36, PM-37 | 3 | Listo |
| RF-11 | Iniciar sesión como administrador | RN-13, RN-14, RN-15 | Login · Ventana de inicio de sesión | P4-01 a P4-17 · PM-01 a PM-05 · EM-01 | 4 | Listo |
| RF-12 | Consultar el historial de servicios de un vehículo | — | Vehículos → "Historial" · Vehículos → historial | P3-19 · PM-26 · EM-08 | 3 | Listo |
| RF-13 | Ver el resumen general del taller (vehículos en taller, citas de hoy, clientes registrados, próximas citas y alertas de inventario) | RN-02, RN-06, RN-16 | Resumen · Resumen | P65-01 a P65-08 · PM-06, PM-07 | 6.5 | Listo |

> Las pantallas siguen los mockups de `docs/diseno/mockups/`, con los ajustes que lista su `README.md`.

Además, hay pruebas que no son de un solo requisito:

- **P0-1 a P0-3:** conexión con la base y verificación de salud de la API.
- **P1-5 y P1-6:** relaciones del ORM y estructura de la base intacta.
- **P2-26, P2-30 a P2-37, P2-39 a P2-41:** formato único de errores en español, datos que no llegan a la base y entradas inválidas.
- **P5-09 y P5-10:** CORS (solo el frontend puede llamar a la API).
- **PM-40 y EM-12:** aviso claro cuando el backend está apagado.
- **PM-43 y PM-44:** tiempo de respuesta y tablet (ver la sección 4).

---

## 2. Reglas de negocio

El texto completo de cada regla está en `docs/database.md`, sección 5. Aquí se indica **dónde se cumple** y **qué pruebas la revisan**. En el código, cada regla se cita con un comentario `# RN-xx`.

| ID | Regla (resumen) | Dónde se cumple | Pruebas |
|---|---|---|---|
| RN-01 | No descontar más piezas de las que hay | Base (`CHECK cantidad >= 0`) y backend (responde "Stock insuficiente" antes) | P3-29, P3-30 · PM-33 · EM-10 |
| RN-02 | `cantidad <= stock_minimo` es Stock bajo y genera alerta | Backend (cálculo) | P2-13, P2-14, P3-33 · PM-34 |
| RN-03 | El precio es mayor a 0 | Backend y formularios (la base permite 0) | P2-10, P2-11 · PM-10, PM-11 · EM-02 |
| RN-04 | Cantidad y stock mínimo no negativos | Base (`CHECK`) y backend | P2-07, P2-08, P2-09 · PM-12 |
| RN-05 | Valor del inventario = Σ(cantidad × precio) | Backend (cálculo) | P2-18, P5-06 · PM-15 |
| RN-06 | Estados de cita: Pendiente, En proceso, Terminada, Cancelada | Base (`CHECK`) y backend | P1-4, P3-23, P3-24, P3-25 · PM-27, PM-31 |
| RN-07 | Agregar una pieza a una cita la descuenta en la misma transacción | Backend (transacción) | P3-27, P3-31, P3-35 · PM-32, PM-35 · EM-09 |
| RN-08 | El precio del renglón se copia al agregar la pieza y ya no cambia | Backend | P3-28 · PM-36 |
| RN-09 | Total de la cita = mano de obra + Σ(cantidad × precio del renglón) | Backend (cálculo) | P3-19, P3-39 · PM-32 |
| RN-10 | Cancelar una cita regresa sus piezas al stock; su total es 0 | Backend (transacción) | P3-37, P3-38 · PM-38 · EM-11 |
| RN-11 | Una cita Terminada o Cancelada queda cerrada | Backend | P3-25, P3-26, P3-34, P3-36 · PM-39 |
| RN-12 | Toda cita pertenece a un vehículo y todo vehículo a un cliente | Base (llaves foráneas) y backend | P3-12, P3-21, P3-44 · PM-22 |
| RN-13 | Solo el administrador inicia sesión | Diseño (no hay cuentas de clientes) y backend (rutas protegidas) | P4-05, P4-06, P4-09, P65-02 · PM-04, PM-05 |
| RN-14 | El nombre de usuario del administrador es único | Base (`UNIQUE`) y `crear_admin.py` | P4-12, P4-14 |
| RN-15 | Contraseñas con hash seguro, nunca en texto plano | Backend (bcrypt) | P4-11, P4-13, P4-17 · PM-02 |
| RN-16 | Nivel de stock: Crítico, Stock bajo o Suficiente | Backend (cálculo); la web y el escritorio lo muestran con color | P5-01 a P5-08, P65-07 · PM-08, PM-15, PM-16 · EM-03 |

---

## 3. Casos de uso (A08)

Los casos de uso están en `docs/diseno/casos_de_uso.puml`.

| ID | Caso de uso | Requisitos que lo resuelven |
|---|---|---|
| CU-01 | Iniciar sesión | RF-11 |
| CU-02 | Gestionar refacciones | RF-01, RF-02, RF-03 |
| CU-03 | Registrar orden de servicio y descontar refacciones | RF-08, RF-09, RF-10 |
| CU-04 | Validar existencia | RF-09 (RN-01) |
| CU-05 | Actualizar alerta de stock | RF-04 (RN-02, RN-16) |
| CU-06 | Consultar alertas | RF-04, RF-13 |
| CU-07 | Registrar cliente y vehículo | RF-06, RF-07 |
| CU-08 | Consultar historial | RF-12 |
| CU-09 | Reabastecer refacción (registrar entrada) | RF-03 (ver nota) |
| CU-10 | Buscar cliente por nombre o placa | RF-06, RF-07 (ver nota) |

Dos casos de uso se resuelven de otra forma:

- **CU-09 Reabastecer refacción:** se hace editando la cantidad de la refacción (RF-03). No hay un registro separado de entradas con fecha y proveedor; está en "Mejoras futuras" del `README.md`.
- **CU-10 Buscar cliente por nombre o placa:** en Clientes se busca por nombre o teléfono, y en Vehículos por placa o por nombre del propietario. Desde el vehículo se llega a su historial.

---

## 4. Requisitos no funcionales

| ID | Requisito | Cómo se cumple | Pruebas |
|---|---|---|---|
| RNF-01 | Interfaz en español, usable en escritorio | Todas las pantallas y mensajes de la web y del escritorio están en español; la API responde los errores en español | P2-31 a P2-37 · PM-01 a PM-44 · PM-44 (tablet) |
| RNF-02 | Contraseñas guardadas con hash seguro (bcrypt) | `backend/app/seguridad.py`; las credenciales de la base van en `backend/.env`, que no se sube | P4-11, P4-13, P4-17 |
| RNF-03 | El código del backend tiene pruebas automáticas para cada regla de negocio | 137 pruebas con `pytest`; la sección 2 muestra que ninguna regla queda sin prueba | `pytest` en `backend/` |
| RNF-04 | El sistema funciona en local (Windows + PostgreSQL) | Instalación con el `README.md` y los scripts de `db/` | Instalación en una computadora limpia siguiendo el README |

---

## 5. Relación con A05

A05 es la planeación del equipo (octubre de 2026). El sistema se construyó después, y algunas decisiones cambiaron parte de lo planeado. Aquí están las dos cosas: lo que se cumple y lo que cambió.

### 5.1 Lo que sí se cumple

| A05 | Requisitos del sistema |
|---|---|
| RF-01 / HU-01 (registrar, actualizar y consultar refacciones) | RF-01 a RF-03 |
| RF-02 / HU-02 (descontar lo usado en una orden y avisar si no alcanza) | RF-09 (RN-01, RN-07) |
| RF-03 / HU-03 (alerta visual de stock mínimo) | RF-04, RF-13 (RN-02, RN-16) |
| RF-04 / HU-04 (clientes, vehículos e historial) | RF-06, RF-07, RF-10, RF-12 |
| RNF-02 (acceso con usuario y contraseña con hash) | RF-11 (RN-13 a RN-15) |

### 5.2 Diferencias

| Qué decía A05 | Qué se hizo |
|---|---|
| Base de datos MySQL | PostgreSQL, autorizado por el profesor |
| Front end en Python | Web en React, más la versión de escritorio en Python (PySide6) que pidió el profesor |
| Framework Django o Flask | FastAPI |
| La refacción tiene clave | Se quitó la clave (ajuste del mockup de inventario) |
| Acceso por roles (administradora y mecánico) | Un solo rol: administrador (RN-13) |
| La refacción aparece en rojo al llegar al mínimo | Dos niveles: amarillo (Stock bajo) y rojo (Crítico) (RN-16) |
| Buscar al cliente y ver su perfil con servicios y refacciones | Vehículos → buscar por placa o nombre del dueño → Historial → cada cita con sus refacciones |
| Funciona en PC y tablet (RNF-04) | Diseñado para escritorio; se verifica en tablet con PM-44 |
| RNF-01, RNF-03, CE3 y CE4 (3 clics, menos de 1 minuto, menos de 2 segundos) | Se miden con PM-41 a PM-43 |
| M3: 50 clientes y 30 órdenes de servicio | Se cumple con datos de demostración ficticios: 50 clientes, 54 vehículos y 35 citas (`db/02_datos.sql`) |
| Control de entradas y salidas | Las salidas se registran en las citas; las entradas, editando la cantidad (CU-09) |

---

> El equipo actualiza la columna **Estado** de la sección 1 al cerrar cada fase.
