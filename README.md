# ADSO Hotel

Aplicaci?n web para la gesti?n de un hotel (proyecto formativo).

- **Backend:** FastAPI + SQLAlchemy + PostgreSQL
- **Frontend:** Vue 3 + Vite + Tailwind CSS
- **Autenticaci?n:** OAuth2 Password + JWT Bearer + hashing de contrase?a (bcrypt)

## Estructura

```text
backend/    API REST (auth, usuarios, habitaciones, configuraci?n, galer?a)
frontend/   Aplicaci?n web (vistas p?blicas y panel administrativo)
```

## 1. Ejecutar el backend

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
uvicorn main:app --reload
```

API: http://127.0.0.1:8000  
Swagger: http://127.0.0.1:8000/docs

> Ajusta `backend/.env` con tu conexi?n PostgreSQL (`DATABASE_URL`) y `SECRET_KEY`.

## 2. Ejecutar el frontend

En otra terminal:

```powershell
cd frontend
npm install
npm run dev
```

App: http://localhost:5173

> `frontend/.env` ya incluye `VITE_BACKEND_URL=http://127.0.0.1:8000`.

## Datos de ejemplo

Con el entorno del backend activo:

```powershell
cd backend
python seed_data.py
```

Credenciales admin de ejemplo:
- Correo: `admin@adsohotel.com`
- Contrase?a: `Admin123*`

## Funcionalidades principales

- Login y registro (OAuth2/JWT).
- Protecci?n de rutas de administraci?n en frontend (Vue Router) y backend (Bearer + rol admin).
- CRUD de habitaciones y gesti?n de configuraci?n/galer?a.
- Consumo de API REST desde Vue 3 con Axios.

## Evidencias (punto 4 gu?a)

- **Conocimiento:** cuestionario t?cnico.
- **Desempe?o:** sustentaci?n en vivo (integraci?n Vue 3 ? FastAPI, flujo JWT y consultas en PostgreSQL).
- **Producto:** c?digo fuente funcional backend (FastAPI + PostgreSQL + OAuth2/JWT) y frontend (Vue 3 + Tailwind CSS).
