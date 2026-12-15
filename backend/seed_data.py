"""Carga datos de ejemplo para que el proyecto se pueda calificar fácilmente.

Uso (desde la carpeta backend, con el entorno virtual activo):
    python seed_data.py

El script es idempotente: no duplica habitaciones, configuración ni usuarios.
"""

from sqlalchemy import text

from db.database import Base, SessionLocal, engine
from core.security import hash_password
from models.config_models import SiteConfig
from models.room_model import Room
from models.user_model import User

IMG_ESTANDAR = "/static/images/hotel_estandar.jpg"
IMG_DOBLE = "/static/images/hotel_doble.jpg"
IMG_SUITE = "/static/images/hotel_suite.jpg"
IMG_FAMILIAR = "/static/images/hotel_familiar.jpg"
IMG_CABANA = "/static/images/hotel_cabana.jpg"

ROOMS = [
    {
        "room_number": "101",
        "type": "estandar",
        "description": "Acogedora habitación con cama doble, baño privado y todo lo necesario para un descanso tranquilo.",
        "price_per_night": 180000,
        "capacity": 2,
        "amenities": ["WiFi", "TV", "Aire acondicionado", "Baño privado"],
        "status": "disponible",
        "images": [IMG_ESTANDAR],
        "discount_percent": 20,
    },
    {
        "room_number": "102",
        "type": "doble",
        "description": "Amplia habitación con dos camas, ideal para compartir y disfrutar de una estadía cómoda.",
        "price_per_night": 250000,
        "capacity": 3,
        "amenities": ["WiFi", "TV", "Aire acondicionado", "Baño privado", "Escritorio"],
        "status": "disponible",
        "images": [IMG_DOBLE],
        "discount_percent": 15,
    },
    {
        "room_number": "201",
        "type": "suite",
        "description": "Suite elegante con cama king, sala de estar y una vista privilegiada para ocasiones especiales.",
        "price_per_night": 420000,
        "capacity": 2,
        "amenities": ["WiFi", "TV", "Aire acondicionado", "Jacuzzi", "Minibar", "Vista"],
        "status": "disponible",
        "images": [IMG_SUITE],
        "discount_percent": 25,
    },
    {
        "room_number": "202",
        "type": "Familiar",
        "description": "Espacio perfecto para toda la familia, con camas amplias y ambiente cálido.",
        "price_per_night": 380000,
        "capacity": 5,
        "amenities": ["WiFi", "TV", "Aire acondicionado", "Baño privado", "Nevera"],
        "status": "disponible",
        "images": [IMG_FAMILIAR],
        "discount_percent": 10,
    },
    {
        "room_number": "301",
        "type": "Cabaña",
        "description": "Cabaña rodeada de naturaleza, con terraza privada y el mejor clima para desconectarte.",
        "price_per_night": 500000,
        "capacity": 4,
        "amenities": ["WiFi", "TV", "Terraza", "Baño privado", "Zona BBQ"],
        "status": "disponible",
        "images": [IMG_CABANA],
        "discount_percent": 30,
    },
    {
        "room_number": "302",
        "type": "Suite Presidencial",
        "description": "Nuestra habitación más exclusiva, con amplios espacios y servicio pensado en cada detalle.",
        "price_per_night": 750000,
        "capacity": 2,
        "amenities": ["WiFi", "TV", "Aire acondicionado", "Jacuzzi", "Minibar", "Sala privada"],
        "status": "disponible",
        "images": [IMG_SUITE],
        "discount_percent": 0,
    },
    {
        "room_number": "103",
        "type": "estandar",
        "description": "Habitación estándar adicional, cómoda y luminosa, ideal para descansar.",
        "price_per_night": 195000,
        "capacity": 2,
        "amenities": ["WiFi", "TV", "Aire acondicionado", "Baño privado"],
        "status": "disponible",
        "images": [IMG_ESTANDAR],
        "discount_percent": 10,
    },
    {
        "room_number": "203",
        "type": "suite",
        "description": "Suite adicional con ambiente amplio y vista panorámica.",
        "price_per_night": 450000,
        "capacity": 2,
        "amenities": ["WiFi", "TV", "Aire acondicionado", "Jacuzzi", "Minibar"],
        "status": "disponible",
        "images": [IMG_SUITE],
        "discount_percent": 20,
    },
    {
        "room_number": "303",
        "type": "Cabaña",
        "description": "Cabaña adicional con terraza y zona de descanso al aire libre.",
        "price_per_night": 520000,
        "capacity": 4,
        "amenities": ["WiFi", "TV", "Terraza", "Baño privado", "Zona BBQ"],
        "status": "disponible",
        "images": [IMG_CABANA],
        "discount_percent": 15,
    },
    {
        "room_number": "401",
        "type": "doble",
        "description": "Habitación doble superior con escritorio y baño privado.",
        "price_per_night": 280000,
        "capacity": 3,
        "amenities": ["WiFi", "TV", "Aire acondicionado", "Baño privado", "Escritorio"],
        "status": "disponible",
        "images": [IMG_DOBLE],
        "discount_percent": 5,
    },
]

ADMIN_EMAIL = "admin@adsohotel.com"
ADMIN_PASSWORD = "Admin123*"


def main():
    # Crea las tablas si no existen y asegura la columna de descuentos.
    Base.metadata.create_all(bind=engine)
    with engine.begin() as conn:
        conn.execute(text(
            "ALTER TABLE rooms ADD COLUMN IF NOT EXISTS "
            "discount_percent integer NOT NULL DEFAULT 0"
        ))

    db = SessionLocal()
    try:
        created_rooms = 0
        for data in ROOMS:
            exists = db.query(Room).filter(Room.room_number == data["room_number"]).first()
            if exists:
                continue
            db.add(Room(
                **data,
                created_by="seed@adsohotel.com",
                updated_by="seed@adsohotel.com",
            ))
            created_rooms += 1

        if not db.query(SiteConfig).first():
            db.add(SiteConfig(
                hotel_name="ADSO Hotel",
                nit="00000000-0",
                address="SENA, Calle 22, Puerto Asís, Putumayo",
                phone="300-0000000",
                email="admin@adsohotel.com",
                google_maps_embed=(
                    "https://www.google.com/maps?q=0.5050531,-76.499516"
                    "&z=17&hl=es&output=embed"
                ),
                menu=[
                    {"title": "Inicio", "path": "/"},
                    {"title": "Habitaciones", "path": "/rooms"},
                    {"title": "Galeria", "path": "/gallery"},
                ],
                social_networks=[],
            ))

        admin = db.query(User).filter(User.email == ADMIN_EMAIL).first()
        if not admin:
            db.add(User(
                names="Administrador",
                surnames="ADSO",
                document_type="CC",
                document_number="1000000000",
                email=ADMIN_EMAIL,
                role="Admin",
                disabled=False,
                password=hash_password(ADMIN_PASSWORD),
            ))

        db.commit()

        total_rooms = db.query(Room).count()
        print(f"Habitaciones creadas en esta ejecución: {created_rooms}")
        print(f"Total de habitaciones: {total_rooms}")
        print(f"Usuario administrador: {ADMIN_EMAIL} / {ADMIN_PASSWORD}")
        print("Datos de ejemplo cargados correctamente.")
    finally:
        db.close()


if __name__ == "__main__":
    main()
