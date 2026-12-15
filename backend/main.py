from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from core.config import settings
from db.database import Base, engine
from routers import auth, config, gallery, rooms, users

Base.metadata.create_all(bind=engine)

app = FastAPI(title="ADSO Hotel API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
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

# Archivos est?ticos del backend (im?genes, logos)
app.mount("/static", StaticFiles(directory="static"), name="static")
