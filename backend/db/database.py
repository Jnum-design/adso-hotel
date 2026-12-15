import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv

db_dir = os.path.dirname(os.path.abspath(__file__))
env_path = os.path.join(os.path.dirname(db_dir), ".env")
load_dotenv(dotenv_path=env_path)

# Si existe DATABASE_URL en .env la usa; si no, usa la conexi?n local por defecto.
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+psycopg://postgres:12345@localhost:5433/dbhotel")

# Compatibilidad: permite postgresql:// y lo adapta al driver psycopg v3.
if DATABASE_URL.startswith("postgresql://"):
    DATABASE_URL = DATABASE_URL.replace("postgresql://", "postgresql+psycopg://", 1)

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()  # permite la conexi?n entre clases y tablas


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
