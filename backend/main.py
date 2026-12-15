from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from db.database import engine, Base
from routers import config, users, auth, rooms, gallery

Base.metadata.create_all(bind=engine)

app = FastAPI(title="ADSO Hotel API")

origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "http://localhost:8000",
    "http://127.0.0.1:8000",
    "*",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# Rutas de la API
app.include_router(config.router)
app.include_router(users.router)
app.include_router(auth.router)
app.include_router(rooms.router)
app.include_router(gallery.router)
# Archivos estáticos del backend (imágenes, logos)
app.mount("/static", StaticFiles(directory="static"), name="static")