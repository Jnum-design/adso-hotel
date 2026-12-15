# ADSO Hotel

Proyecto de gesti?n hotelera (proyecto formativo ADSO) con stack:

- **Backend:** Python 3.12 + FastAPI + SQLAlchemy + PostgreSQL
- **Frontend:** Vue 3 (Composition API) + Vite + Tailwind CSS + Axios + Vue Router + Pinia
- **Autenticaci?n:** OAuth2 Password + hashing de contrase?a (bcrypt) + JWT Bearer
- **Pruebas API:** Swagger UI (`/docs`) y colecci?n Postman en `docs/`

## Estructura

```text
backend/    API REST (auth, usuarios, habitaciones, configuraci?n, galer?a)
frontend/   Aplicaci?n web (vistas p?blicas y panel administrativo)
docs/       Colecci?n Postman para pruebas de la API
docker-compose.yml
```

## 1) Ejecuci?n con Docker (recomendado para entrega)

Requisitos: Docker Desktop.

```powershell
docker compose up --build
```

Servicios:
- Frontend: http://localhost:5173
- Backend API: http://localhost:8000
- Swagger UI: http://localhost:8000/docs
- PostgreSQL: localhost:5433 (usuario `postgres`, password `postgres`, db `dbhotel`)

### Cargar datos de ejemplo (dentro del contenedor backend)

```powershell
docker compose exec backend python seed_data.py
```

Credenciales admin de ejemplo:
- Correo: `admin@adsohotel.com`
- Contrase?a: `Admin123*`

## 2) Ejecuci?n local (sin Docker)

### Backend

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

Ajusta `backend/.env` (especialmente `DATABASE_URL` y `SECRET_KEY`) y luego ejecuta:

```powershell
uvicorn main:app --reload
```

API: http://127.0.0.1:8000  
Swagger: http://127.0.0.1:8000/docs

### Frontend

```powershell
cd frontend
npm install
Copy-Item .env.example .env
npm run dev
```

App: http://127.0.0.1:5173

## 3) Migraciones (Alembic)

El proyecto incluye configuraci?n de Alembic en `backend/alembic/`.

> Nota: el backend actualmente crea tablas autom?ticamente al iniciar (`Base.metadata.create_all`) para facilitar la ejecuci?n local. Alembic queda listo para el flujo de migraciones exigido por la gu?a.

Comandos (desde `backend/`, con venv activo y `.env` configurado):

```powershell
alembic revision --autogenerate -m "initial"
alembic upgrade head
```

## 4) Flujo de autenticaci?n JWT (para sustentaci?n)

1. Registrar usuario (opcional): `POST /auth/register`
2. Login OAuth2 Password: `POST /auth/login` (form-data `username`, `password`)
3. Copiar `access_token` y usar en endpoints protegidos:
   - Header: `Authorization: Bearer <token>`
4. Probar endpoint protegido: `GET /users/me`

En el frontend:
- Login en `/login`
- El token se guarda en `localStorage` y Axios lo env?a por interceptor
- Las rutas `/admin/*` est?n protegidas con guard de Vue Router (requiere sesi?n y rol admin)

## 5) Pruebas de API (Postman / Insomnia)

Importar la colecci?n:
- `docs/ADSO-Hotel.postman_collection.json`

La colecci?n incluye:
- Login OAuth2 (`/auth/login`) y guardado autom?tico del token (script de test en Postman)
- `GET /users/me` (protegido)
- CRUD de habitaciones (`/rooms`) con Bearer token
- Registro de usuario

Tambi?n puedes probar todo en Swagger UI: http://127.0.0.1:8000/docs

## 6) Endpoints principales

- `POST /auth/login` (OAuth2 Password, devuelve JWT)
- `POST /auth/register`
- `GET /users/me` (protegido)
- `GET /rooms/` (p?blico) / `POST /PUT /DELETE /rooms/{id}` (admin)
- `GET/PUT /config` (admin para escritura)
- `GET/POST/DELETE /gallery` (admin para escritura)

## 7) Notas de entrega (gu?a SENA)

- Incluir este c?digo fuente (backend + frontend).
- Incluir `docker-compose.yml` y Dockerfiles.
- Incluir colecci?n Postman (`docs/`).
- Incluir enlace al repositorio GitHub con commits.
- Comprimir en un `.zip` con el nombre: `aplicativo_proyecto_NOMBRE_APELLIDO.zip` (sin incluir `node_modules`, `.venv`, `dist`, `__pycache__`).
