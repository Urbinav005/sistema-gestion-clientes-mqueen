# Pruebas manuales

Este documento guarda las pruebas que se hacen **a mano**, usando el sistema como lo usaría el administrador del taller. Complementan las pruebas automáticas (`pytest`: 137 en el backend y 42 en la aplicación de escritorio). Las automáticas revisan la API y la lógica. Estas revisan lo que ve el usuario: pantallas, mensajes y el recorrido completo.

Hay dos grupos:

- **Web (PM-01 a PM-44):** la aplicación de React en el navegador. PM-41 a PM-44 miden los requisitos no funcionales y los criterios de éxito de la planeación (A05).
- **Escritorio (EM-01 a EM-12):** la aplicación de PySide6. Son pocas porque usa la misma API que la web y ya tiene sus pruebas automáticas.

**Cómo se marca el resultado.** En **Resultado obtenido** se escribe ✅ si pasó igual que el resultado esperado, o ❌ con una nota corta de lo que pasó si falló. En **Fecha** va el día en que se corrió (`2026-12-08`). En **Quién** va el nombre de quien la corrió. Cada fallo se registra además como un *Issue* en GitHub, con el ID de la prueba en el título.

---

## 1. Preparación

1. **Base de datos:** PostgreSQL encendido, con la base del proyecto cargada (ver `db/README.md`).
2. **Backend:** en una terminal, desde `backend/` y con su entorno virtual activado:
   ```powershell
   uvicorn app.main:app --reload
   ```
3. **Web:** en otra terminal, desde `frontend/`:
   ```powershell
   npm run dev
   ```
   Abrir `http://localhost:5173` en Chrome o Edge.
4. **Escritorio** (solo para EM-01 a EM-12): en otra terminal, desde `escritorio/` y con su entorno virtual activado:
   ```powershell
   python main.py
   ```
5. Tener a la mano el usuario y la contraseña del administrador.

### Regla de los datos de prueba

Todo lo que se crea durante las pruebas lleva **"PRUEBA"** en el nombre (clientes y refacciones) o placas que empiezan con **"PRB-"**. Así, al terminar, se pueden encontrar y borrar sin tocar los datos reales.

- Las refacciones **reales** del catálogo no se editan. Solo se usa la pieza con `id_pieza` 4 para **intentar** borrarla (y que el sistema no lo permita).
- Las pruebas se corren **en orden** dentro de cada bloque, porque algunas usan lo que creó la anterior (por ejemplo, PM-27 usa el vehículo de PM-22).

---

## 2. Web (PM-01 a PM-44)

### 2.1 Acceso

| ID | Requisito y reglas | Pasos | Resultado esperado | Resultado obtenido | Fecha | Quién |
|---|---|---|---|---|---|---|
| PM-01 | RF-11, RN-13, RN-15 | Escribir el usuario y la contraseña correctos y dar clic en "Entrar". | Llega al Resumen. | ✅ | 2026-12-04 | Rodolfo Urbina |
| PM-02 | RF-11, RN-15 | Escribir el usuario correcto y una contraseña equivocada; "Entrar". | "Usuario o contraseña incorrectos"; el campo de contraseña se vacía. | ✅ | 2026-12-04 | Rodolfo Urbina |
| PM-03 | RF-11 | Dejar los dos campos vacíos; "Entrar". | "El usuario es obligatorio" y "La contraseña es obligatoria", cada uno bajo su campo. | ✅ | 2026-12-04 | Rodolfo Urbina |
| PM-04 | RN-13 | Sin sesión iniciada, escribir en la barra de direcciones `http://localhost:5173/inventario`. | Regresa al login. | ✅ | 2026-12-04 | Rodolfo Urbina |
| PM-05 | RN-13 | 1. Iniciar sesión y dar clic en "Cerrar sesión"; abrir `/inventario`. 2. Iniciar sesión otra vez y abrir el sistema en una pestaña nueva. | Las dos veces pide iniciar sesión. | ✅ | 2026-12-04 | Rodolfo Urbina |

### 2.2 Resumen

| ID | Requisito y reglas | Pasos | Resultado esperado | Resultado obtenido | Fecha | Quién |
|---|---|---|---|---|---|---|
| PM-06 | RF-13, RN-02, RN-16 | Anotar los números de las 4 tarjetas del Resumen y compararlos con Inventario, Clientes y la agenda de hoy. | Los números coinciden. | ✅ Stock bajo o crítico 16 = 11 bajo + 5 crítico; citas de hoy 0; 50 clientes. | 2026-12-04 | Rodolfo Urbina |
| PM-07 | RF-13, RN-16 | Revisar la lista "Alertas de inventario" y dar clic en "Ver inventario". | Las críticas (rojas) aparecen primero; "Ver inventario" abre Inventario. | ✅ | 2026-12-04 | Rodolfo Urbina |

### 2.3 Inventario

| ID | Requisito y reglas | Pasos | Resultado esperado | Resultado obtenido | Fecha | Quién |
|---|---|---|---|---|---|---|
| PM-08 | RF-01, RN-16 | "Nueva refacción": nombre "PRUEBA Filtro", cantidad 2, mínimo 6, precio 95.50. Leer el aviso y guardar. | Antes de guardar, aviso de nivel Crítico; después aparece en la tabla con etiqueta roja. | ✅ | 2026-12-04 | Rodolfo Urbina |
| PM-09 | RF-01 | "Nueva refacción" y guardar el formulario vacío. | Un mensaje bajo cada campo obligatorio; no se guarda. | ✅ | 2026-12-04 | Rodolfo Urbina |
| PM-10 | RF-01, RN-03 | Llenar una refacción con precio `0`. | "El precio debe ser mayor a 0". | ✅ | 2026-12-04 | Rodolfo Urbina |
| PM-11 | RF-01, RN-03 | Precio `10.999`. | "El precio solo puede tener 2 decimales". | ✅ | 2026-12-05 | Rodolfo Urbina |
| PM-12 | RF-01, RN-04 | Cantidad `-1`. | "La cantidad no puede ser negativa". | ✅ | 2026-12-05 | Rodolfo Urbina |
| PM-13 | RF-01 | Dar de alta otra refacción con el nombre "PRUEBA Filtro". | "Ya existe una pieza con ese nombre". | ✅ | 2026-12-05 | Rodolfo Urbina |
| PM-14 | RF-02 | Buscar "bujia" y luego "bujía". | Las dos búsquedas muestran las mismas bujías. | ✅ | 2026-12-05 | Rodolfo Urbina |
| PM-15 | RF-02, RF-04, RF-05, RN-05, RN-16 | Elegir el filtro "Crítico" y revisar las tarjetas de arriba. | Solo se ven piezas rojas. Suficiente + Stock bajo + Crítico = Productos registrados. Se ve el valor del inventario. | ✅ | 2026-12-05 | Rodolfo Urbina |
| PM-16 | RF-03, RN-16 | Editar "PRUEBA Filtro" y poner cantidad 10. | La etiqueta pasa a Suficiente y las tarjetas cambian. | ✅ | 2026-12-05 | Rodolfo Urbina |
| PM-17 | RF-03 | 1. Eliminar "PRUEBA Filtro" (confirmar). 2. Intentar eliminar la pieza con `id_pieza` 4. | La primera desaparece. La segunda dice "No se puede eliminar: la pieza ya se usó en citas". | ✅ Para el paso 2 se usó "Aceite 5W-30", que ya se usó en citas. | 2026-12-05 | Rodolfo Urbina |

### 2.4 Clientes

| ID | Requisito y reglas | Pasos | Resultado esperado | Resultado obtenido | Fecha | Quién |
|---|---|---|---|---|---|---|
| PM-18 | RF-06 | "Nuevo cliente": "PRUEBA Ramón Núñez", con teléfono y sin correo. | Aparece en la lista sin acentos y con "Sin vehículos". | ✅ | 2026-12-05 | Rodolfo Urbina |
| PM-19 | RF-06 | "Nuevo cliente" con el teléfono vacío y el correo `abc`. | "El teléfono es obligatorio" y "El correo no tiene un formato válido". | ✅ | 2026-12-05 | Rodolfo Urbina |
| PM-20 | RF-06 | Dar de baja a un cliente que tenga una cita Pendiente. | "No se puede dar de baja: el cliente tiene citas pendientes o en proceso". | ✅ | 2026-12-05 | Rodolfo Urbina |
| PM-21 | RF-06 | Dar de baja a un cliente PRUEBA sin citas abiertas; marcar "Mostrar dados de baja"; dar clic en "Reactivar". | Desaparece, luego aparece con "Dado de baja" y al final regresa a la lista. | ✅ | 2026-12-05 | Rodolfo Urbina |

### 2.5 Vehículos

| ID | Requisito y reglas | Pasos | Resultado esperado | Resultado obtenido | Fecha | Quién |
|---|---|---|---|---|---|---|
| PM-22 | RF-07, RN-12 | Desde el cliente "PRUEBA Ramón Núñez", "Agregar vehículo" con placas `prb-001`. | El cliente ya viene elegido; la lista queda filtrada por él; las placas se guardan en mayúsculas (`PRB-001`). | ✅ | 2026-12-05 | Rodolfo Urbina |
| PM-23 | RF-07 | Dar de alta otro vehículo con placas `PRB-001`. | "Ya existe un vehículo con esas placas". | ✅ | 2026-12-05 | Rodolfo Urbina |
| PM-24 | RF-07 | Dar de alta un vehículo con año `1900`. | "El año debe estar entre 1950 y 2100". | ✅ | 2026-12-05 | Rodolfo Urbina |
| PM-25 | RF-07 | En Vehículos, buscar "nunez". | Aparece el vehículo del cliente PRUEBA. | ✅ | 2026-12-05 | Rodolfo Urbina |
| PM-26 | RF-12 | Dar clic en "Historial" de un vehículo que ya tenga citas; luego en "Ver" de una cita. | Se ven sus citas con estado y total; "Ver" abre cada una. | ✅ | 2026-12-05 | Rodolfo Urbina |

### 2.6 Citas

| ID | Requisito y reglas | Pasos | Resultado esperado | Resultado obtenido | Fecha | Quién |
|---|---|---|---|---|---|---|
| PM-27 | RF-08, RN-06 | "Agendar cita" para hoy a las 19:30, vehículo `PRB-001`, mano de obra 350. | Abre el detalle: Pendiente, **19:30**, el mismo día. | ✅ | 2026-12-05 | Rodolfo Urbina |
| PM-28 | RF-08 | "Agendar cita" y guardar el formulario vacío. | Un mensaje bajo cada campo. | ✅ | 2026-12-05 | Rodolfo Urbina |
| PM-29 | RF-08 | En la agenda: "Semana siguiente", "Semana anterior", "Hoy" y el filtro "Pendiente". | Cambian los días y la lista; la cita de PM-27 aparece hoy. | ✅ | 2026-12-05 | Rodolfo Urbina |
| PM-30 | RF-08 | En el detalle de la cita de PM-27, "Editar datos" y cambiar el motivo. | Se guarda y se ve en el detalle. | ✅ | 2026-12-05 | Rodolfo Urbina |
| PM-31 | RF-08, RN-06 | En la misma cita, "Iniciar servicio". | Pasa a En proceso; en Vehículos, "Última visita" de `PRB-001` muestra la fecha. | ✅ | 2026-12-05 | Rodolfo Urbina |

### 2.7 Refacciones usadas y ticket

| ID | Requisito y reglas | Pasos | Resultado esperado | Resultado obtenido | Fecha | Quién |
|---|---|---|---|---|---|---|
| PM-32 | RF-09, RF-10, RN-07, RN-09 | Crear en Inventario "PRUEBA Ticket" (cantidad 10, mínimo 2, precio 100). En la cita de PM-27, agregar 1. | La pieza baja a 9 en Inventario; total = mano de obra + refacciones. | ✅ | 2026-12-05 | Rodolfo Urbina |
| PM-33 | RF-09, RN-01 | Agregar 99 de "PRUEBA Ticket". | "Stock insuficiente: solo hay 9" bajo la cantidad; no se agrega. | ✅ | 2026-12-05 | Rodolfo Urbina |
| PM-34 | RF-09, RN-02 | Agregar 7 de "PRUEBA Ticket" (quedan 2). | Aviso amarillo "Stock bajo: quedan 2 de …"; el renglón suma 1 + 7 = 8. | ✅ | 2026-12-05 | Rodolfo Urbina |
| PM-35 | RF-09, RN-07 | "Quitar" el renglón de "PRUEBA Ticket" (8 piezas). | El total baja a solo la mano de obra y la pieza vuelve a 10 en Inventario. | ✅ | 2026-12-05 | Rodolfo Urbina |
| PM-36 | RF-10, RN-08 | En la cita, agregar otra vez 1 "PRUEBA Ticket" (precio 100). En Inventario, cambiar su precio a 150 y volver al detalle de la cita. | El renglón conserva el precio de 100. | ✅ | 2026-12-05 | Rodolfo Urbina |
| PM-37 | RF-10 | "Imprimir ticket". | La vista previa muestra solo el ticket, sin menú ni botones. | ✅ | 2026-12-05 | Rodolfo Urbina |
| PM-38 | RF-08, RN-10 | Agendar otra cita a un vehículo PRUEBA, agregarle 1 "PRUEBA Ticket" y dar clic en "Cancelar cita". | Pide confirmación; queda Cancelada, total $0.00 y la pieza regresa al inventario. | ✅ | 2026-12-05 | Rodolfo Urbina |
| PM-39 | RF-08, RN-11 | "Terminar servicio" en la cita de PM-27. | Queda Terminada, sin botones ni formulario de refacciones; "Editar" ya no deja cambiar nada. | ✅ | 2026-12-05 | Rodolfo Urbina |

### 2.8 General y criterios de A05

| ID | Requisito y reglas | Pasos | Resultado esperado | Resultado obtenido | Fecha | Quién |
|---|---|---|---|---|---|---|
| PM-40 | — | Apagar `uvicorn` (Ctrl + C en su terminal) y recargar cualquier pantalla. | "No se pudo conectar con el servidor. Revisa que el backend esté encendido." | ✅ | 2026-12-05 | Rodolfo Urbina |
| PM-41 | A05 RNF-01 | Desde el detalle de una cita abierta, registrar una refacción usada contando los clics. | 3 clics o menos (elegir refacción, cantidad, "Agregar"). | ✅ 3 clics la primera vez; 2 al repetir con la misma refacción. | 2026-12-04 | Rodolfo Urbina |
| PM-42 | A05 CE4 | Repetir PM-41 diez veces con cronómetro y anotar cada tiempo. | Promedio menor a 1 minuto. | ✅ Promedio de 3 s (tabla de abajo). | 2026-12-04 | Rodolfo Urbina |
| PM-43 | A05 RNF-03, CE3 | Con F12 → pestaña "Red", abrir Inventario, Clientes y la Agenda, y agregar una refacción a una cita. Leer la columna "Tiempo". | Cada petición tarda menos de 2 segundos. | ✅ La más lenta tardó 316 ms (una petición *preflight* de `resumen`). | 2026-12-04 | Rodolfo Urbina |
| PM-44 | A05 RNF-04 | Con F12 → vista de dispositivo a 1024 × 768 (tablet horizontal), revisar Login, Resumen, Inventario y Detalle de cita. | Todo se puede leer y usar sin cortar botones. | ✅ | 2026-12-05 | Rodolfo Urbina |

**Tiempos de PM-42** (segundos):

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Promedio |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | **3 s** |

Se midió con el cronómetro de un celular, al segundo, desde elegir la refacción hasta que aparece en la lista de la cita.

---

## 3. Escritorio (EM-01 a EM-12)

Se corren con la aplicación de escritorio abierta y el backend encendido. Usan la misma regla de datos de prueba.

> "EM" quiere decir "escritorio, manual". Las pruebas automáticas de `escritorio/tests/` se numeran aparte, con "E-".

| ID | Requisito y reglas | Pasos | Resultado esperado | Resultado obtenido | Fecha | Quién |
|---|---|---|---|---|---|---|
| EM-01 | RF-11, RN-15 | Entrar con la contraseña equivocada; después con la correcta. | Primero, aviso bajo el formulario; después entra a la ventana principal. | ✅ | 2026-12-05 | Rodolfo Urbina |
| EM-02 | RF-01, RN-03 | En Inventario, alta de "PRUEBA Escritorio" con precio `0`. | Mensaje bajo el campo del precio; no se guarda. | ✅ | 2026-12-05 | Rodolfo Urbina |
| EM-03 | RF-01, RF-03, RN-16 | Alta correcta de "PRUEBA Escritorio"; editar su cantidad; eliminarla. | La tabla y el nivel de stock cambian en cada paso. | ✅ | 2026-12-05 | Rodolfo Urbina |
| EM-04 | RF-03 | Intentar eliminar una pieza ya usada en citas (`id_pieza` 4). | Aviso de que no se puede eliminar. | ✅ Se usó "Aceite 5W-30", que ya se usó en citas. | 2026-12-05 | Rodolfo Urbina |
| EM-05 | RF-06 | En Clientes, alta de un cliente PRUEBA con correo `abc`. | Mensaje de correo inválido. | ✅ | 2026-12-05 | Rodolfo Urbina |
| EM-06 | RF-06 | Dar de baja a un cliente PRUEBA sin citas abiertas; marcar "Mostrar dados de baja"; reactivarlo. | Desaparece, aparece como dado de baja y regresa. | ✅ | 2026-12-05 | Rodolfo Urbina |
| EM-07 | RF-07 | En Vehículos, alta de `PRB-002` con año 1900. | Mensaje del año. | ✅ | 2026-12-05 | Rodolfo Urbina |
| EM-08 | RF-12 | Abrir el historial de un vehículo con citas. | Se ven sus citas. | ✅ | 2026-12-05 | Rodolfo Urbina |
| EM-09 | RF-08, RF-09, RN-07 | Agendar una cita a un vehículo PRUEBA y agregarle 1 de una refacción PRUEBA. | El inventario de esa pieza baja. | ✅ | 2026-12-05 | Rodolfo Urbina |
| EM-10 | RF-09, RN-01 | En la misma cita, agregar más piezas de las que hay. | "Stock insuficiente". | ✅ | 2026-12-05 | Rodolfo Urbina |
| EM-11 | RF-08, RN-10 | Cancelar la cita. | La pieza regresa al inventario; total $0.00. | ✅ | 2026-12-05 | Rodolfo Urbina |
| EM-12 | — | Apagar `uvicorn` y usar cualquier pantalla. | Aviso de conexión; la aplicación **no se cierra**. | ✅ | 2026-12-05 | Rodolfo Urbina |

---

## 4. Casos negativos y de seguridad

- **Negativos** (el sistema debe rechazar la acción con un mensaje claro): PM-09 a PM-13, PM-19, PM-23, PM-24 y PM-33; en escritorio, EM-02, EM-04, EM-05, EM-07 y EM-10.
- **Seguridad** (acceso y fallas): PM-02, PM-04, PM-05 y PM-40; en escritorio, EM-01 y EM-12.

---

## 5. Resumen de resultados

Se llena al terminar.

| Grupo | Total | Pasaron ✅ | Fallaron ❌ | No se corrieron | Quién las corrió | Fechas |
|---|---|---|---|---|---|---|
| Web (PM-01 a PM-44) | 44 | 44 | 0 | 0 | Rodolfo Urbina | 2026-12-04 y 2026-12-05 |
| Escritorio (EM-01 a EM-12) | 12 | 12 | 0 | 0 | Rodolfo Urbina | 2026-12-05 |

**Fallos registrados como Issue:**

| ID de la prueba | Issue | Estado |
|---|---|---|
| — | No hubo fallos | — |

Al terminar, los registros "PRUEBA" y "PRB-" se borran de la base con respaldo previo, para que no aparezcan en la demostración.
