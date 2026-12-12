# ADSO Hotel

Proyecto de gestión hotelera con:

- **Backend:** Python + FastAPI + SQLAlchemy + PostgreSQL.
- **Frontend:** Vue 3 + Vite + Tailwind CSS.

## Estructura

```
backend/    API REST (habitaciones, usuarios, configuración, galería)
frontend/   Aplicación web (vistas públicas y panel administrativo)
```

## Backend

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Configura la conexión a PostgreSQL en `backend/db/database.py` y luego ejecuta:

```powershell
uvicorn main:app --reload
```

La API queda disponible en `http://127.0.0.1:8000`.

> Si la tabla `rooms` ya existe, asegúrate de tener la columna de descuentos:
>
> ```sql
> ALTER TABLE rooms
> ADD COLUMN IF NOT EXISTS discount_percent integer NOT NULL DEFAULT 0;
> ```

### Datos de ejemplo

Para cargar las habitaciones, la configuración del sitio y un usuario administrador:

```powershell
python seed_data.py
```

Credenciales del administrador de ejemplo:

- **Correo:** `admin@adsohotel.com`
- **Contraseña:** `Admin123*`

## Frontend

```powershell
cd frontend
npm install
copy .env.example .env
npm run dev
```

La aplicación queda disponible en `http://127.0.0.1:5173`.

## Funcionalidades principales

- Home público con las habitaciones en promoción (solo `discount_percent > 0`).
- Listado público de habitaciones.
- Detalle de cada habitación con imágenes, amenidades y precios con descuento.
- Galería pública de imágenes del hotel.
- Panel administrativo para gestionar habitaciones y configuración del sitio.
