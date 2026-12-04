# Cómo contribuir a Mqueen

Estas son las convenciones que sigue el equipo en el código, en git y al dar una tarea por terminada. Si vas a hacer un cambio, léelas antes.

## 1. Código

### Nombres

- Tablas, columnas, variables, funciones y clases **en español y sin acentos**, igual que en la base de datos: `precio_unitario`, `stock_minimo`, `ClienteApi`, `quitar_acentos`.
- La `ñ` sí se conserva en los datos (por ejemplo, en un nombre de cliente), pero no en los nombres de código: `anio`, no `año`.
- Python: `snake_case` para variables y funciones, `PascalCase` para clases.
- JavaScript: `camelCase` para variables y funciones, `PascalCase` para componentes de React (`DetalleCita.jsx`).

### Comentarios

- **Cada archivo empieza con un comentario de 1 o 2 líneas** que dice qué hace. Por ejemplo:
  ```python
  # Rutas del inventario: alta, consulta, búsqueda, edición y baja de refacciones.
  ```
- Los comentarios van en español y explican el **porqué**, no repiten lo que ya dice el código.
- Donde el código cumple una regla de negocio, se **cita su ID**. Las reglas RN-01 a RN-16 están en `docs/database.md`, sección 5:
  ```python
  # RN-01: no permitir stock negativo
  if pieza.cantidad < cantidad:
      ...
  ```

### Base de datos

- Las tablas están en el esquema `"BD"`, no en `public`.
- El código **no crea, borra ni altera tablas** (nada de `create_all`, `DROP` ni `ALTER`). Un cambio de estructura se discute con el equipo primero.
- El dinero se maneja con `Decimal` en Python y se envía como texto en JSON, nunca con `float`.
- Una operación que toca varias tablas (por ejemplo, agregar una refacción a una cita y descontarla del inventario) va en **una sola transacción**.

### Credenciales

- Las contraseñas y datos de conexión van en `backend/.env`, que **nunca** se sube. Los valores de ejemplo van en `backend/.env.example`.
- Nunca se suben contraseñas, tokens ni claves, ni siquiera de prueba.

### Linters

- **Python** (backend y escritorio): `ruff`. Desde `backend/` o `escritorio/`, con el entorno virtual activado:
  ```powershell
  ruff check .
  ```
- **Frontend**: `oxlint`. Desde `frontend/`:
  ```powershell
  npm run lint
  ```

## 2. Git y GitHub

### Ramas

- `main`: la versión entregada. **Nadie sube cambios directo a `main`**; solo entra por pull request desde `development`.
- `development`: la rama de integración.
- `feature/<nombre-corto>`: una rama por tarea, que sale de `development`. Por ejemplo, `feature/manual-usuario`.

```powershell
git checkout development
git pull
git checkout -b feature/<nombre-corto>
```

### Pull requests

1. Sube tu rama: `git push origin feature/<nombre-corto>`.
2. En GitHub, abre un pull request **hacia `development`** (no hacia `main`).
3. **Otro integrante del equipo** lo revisa y lo aprueba desde su cuenta. Nadie aprueba su propio pull request.
4. Después de la aprobación se fusiona con "Create a merge commit".
5. Todos actualizan su copia local: `git checkout development` y `git pull`.

### Mensajes de commit

En español, con este formato:

```
<tipo>(<módulo>): <resumen corto de lo que hace el sistema>

- <cambio 1>
- <cambio 2>
```

- **Tipos:** `feat` (funcionalidad nueva), `fix` (corrección), `docs` (documentación), `test` (pruebas), `refactor` (reorganizar código sin cambiar lo que hace), `chore` (mantenimiento).
- **Módulo:** la parte del sistema: `inventario`, `clientes`, `vehiculos`, `citas`, `auth`, `frontend`, `escritorio`, `db`, `docs`…
- Ejemplos:
  - `feat(auth): inicio de sesión del administrador con token`
  - `docs(db): scripts de consultas y seguridad de la base`
- Commits pequeños, de un solo tema.
- Prohibido: `git push --force`, reescribir commits ya subidos y borrar ramas de otros.

### Qué no se sube

`.env`, `.venv/`, `node_modules/`, `__pycache__/`, `.pytest_cache/` y respaldos de la base con contraseñas. El `.gitignore` ya excluye los más comunes; revisa `git status` antes de cada commit.

## 3. Definición de Terminado

Una tarea está **terminada** cuando cumple todo esto:

- [ ] Hace lo que pide su requisito (`docs/requisitos.md`) y respeta las reglas de negocio que le aplican, citadas en el código.
- [ ] Cada archivo nuevo tiene su comentario inicial, y los nombres siguen las convenciones de arriba.
- [ ] Tiene pruebas automáticas si cambia el backend o la lógica del escritorio, y **todas las pruebas pasan**:
  ```powershell
  # Desde backend/, con su entorno virtual activado (137 pruebas)
  pytest
  # Desde escritorio/, con su entorno virtual activado (42 pruebas)
  pytest
  ```
- [ ] `ruff check .` y `npm run lint` no marcan errores.
- [ ] Se probó a mano en la aplicación (web o escritorio), y si toca un caso de `docs/pruebas-manuales.md`, ese caso pasa.
- [ ] La documentación que cambia (`README.md`, `docs/requisitos.md`, `docs/database.md`…) está actualizada.
- [ ] Entró a `development` con un pull request revisado y aprobado por otro integrante.
