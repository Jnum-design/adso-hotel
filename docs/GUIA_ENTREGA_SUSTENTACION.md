# Entrega - Gu?a Python/VueJS/PostgreSQL (Punto 4)

## Evidencias exigidas (tabla final)

### 1) Evidencia de conocimiento
- **Entregable:** Cuestionario t?cnico.
- **Temas a dominar:** Python/FastAPI, Pydantic/Type Hints, OAuth2 Password, hashing de contrase?as, JWT Bearer, SQLAlchemy/Alembic, PostgreSQL, Vue 3 (Composition API), Vue Router/Pinia/Axios, CORS, Docker, CRUD.

### 2) Evidencia de desempe?o
- **Entregable:** Sustentaci?n pr?ctica y demostraci?n en vivo de:
  - Integraci?n entre Vue.js 3 y FastAPI.
  - Flujo de autenticaci?n JWT.
  - Consultas en PostgreSQL.

### 3) Evidencia de producto
- **Entregable:** C?digo fuente funcional del:
  - Backend: FastAPI + PostgreSQL + OAuth2/JWT.
  - Frontend: Vue.js 3 + Tailwind CSS.

## Criterios de evaluaci?n
- Codifica los m?dulos del software seg?n el dise?o y est?ndar de codificaci?n.
- Crea servicios web reutilizables.
- Integra los m?dulos del software seg?n los prop?sitos del sistema.
- Incorpora tecnolog?as emergentes/disruptivas seg?n los prop?sitos del software.

## Qu? se debe entregar (actividad 3.4)
- C?digo fuente completo (backend + frontend).
- `Dockerfile` / `docker-compose.yml`.
- Colecci?n de pruebas API (Insomnia/Postman): `docs/ADSO-Hotel.postman_collection.json`.
- URL del repositorio GitHub con historial de commits.
- Archivo comprimido: `aplicativo_proyecto_NOMBRE_APELLIDO.zip` (reemplazar por nombre real) en el Drive asignado.

## Guion r?pido para la sustentaci?n (demo en vivo)

### A. Levantar el proyecto
```powershell
cd C:\JOHAN\adso-hotel
docker compose up --build
# otra terminal
docker compose exec backend python seed_data.py
```
- Frontend: http://localhost:5173
- Backend/Swagger: http://localhost:8000/docs

### B. Mostrar integraci?n Vue 3 + FastAPI
1. Abrir http://localhost:5173 (frontend Vue 3 + Tailwind).
2. Iniciar sesi?n con `admin@adsohotel.com` / `Admin123*`.
3. Navegar al panel admin y listar/crear/editar habitaciones (CRUD). Esto consume la API FastAPI.

### C. Mostrar flujo JWT
1. En Swagger (`/docs`) ejecutar `POST /auth/login` con username=`admin@adsohotel.com`, password=`Admin123*`.
2. Copiar `access_token`.
3. Pulsar **Authorize** en Swagger y pegar `Bearer <token>`.
4. Ejecutar `GET /users/me` (200 con datos del usuario).
5. Mostrar que sin token `/users/me` responde 401.
6. En frontend: mostrar que `/admin/dashboard` est? protegida por guard de Vue Router (sin sesi?n redirige a `/login`).

### D. Mostrar consultas en PostgreSQL
1. Con el contenedor arriba: `docker compose exec db psql -U postgres -d dbhotel -c "SELECT id, email, role FROM users;"`
2. `docker compose exec db psql -U postgres -d dbhotel -c "SELECT id, room_number, type, status FROM rooms;"`
3. Crear/editar una habitaci?n desde frontend o Swagger y volver a consultar para evidenciar el cambio en BD.

## Respuestas base para cuestionario t?cnico (resumen)

- **Python:** lenguaje multiparadigma, interpretado, tipado din?mico con soporte de type hints; muy usado en backend/APIs.
- **FastAPI:** framework ASGI moderno para APIs REST; usa type hints + Pydantic para validaci?n/serializaci?n, genera OpenAPI/Swagger autom?tico y soporta async.
- **ASGI/Uvicorn:** ASGI es la interfaz as?ncrona de servidores Python; Uvicorn es el servidor ASGI que ejecuta FastAPI.
- **Pydantic/Type Hints:** definen esquemas y tipos; validan datos de entrada/salida y generan JSON/schema autom?ticamente.
- **OAuth2 Password + JWT Bearer:** el cliente env?a credenciales a `/auth/login`, el backend valida y devuelve JWT; el cliente env?a `Authorization: Bearer <token>` en rutas protegidas.
- **Hashing de contrase?as:** se guarda un hash irreversible (bcrypt/passlib), nunca texto plano; al login se compara con `verify_password`.
- **JWT:** token firmado (header.payload.signature) con claims (ej. `sub`, `exp`); el backend lo valida en cada request protegida.
- **SQLAlchemy:** ORM que mapea tablas a clases Python; facilita CRUD y relaciones.
- **Alembic:** gestiona migraciones/versionado del esquema de BD.
- **PostgreSQL:** BD relacional robusta, transaccional, usada para persistencia.
- **Vue 3 + Composition API:** frontend reactivo por componentes; Composition API organiza l?gica reutilizable.
- **Vue Router:** navegaci?n SPA; guards protegen rutas privadas.
- **Pinia:** store global para estado (sesi?n/usuario).
- **Axios:** cliente HTTP; interceptor agrega Bearer token.
- **Tailwind CSS:** utilidades CSS para UI responsiva r?pida.
- **CORS:** controla qu? or?genes frontend pueden consumir la API.
- **Docker/Docker Compose:** empaqueta servicios (db/backend/frontend) para ejecutar el mismo entorno.
- **CRUD:** Create, Read, Update, Delete sobre recursos.
