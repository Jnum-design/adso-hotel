from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

SQLALCHEMY_DATABASE_URL = "postgresql://postgres:12345@localhost:5433/dbhotel"
engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base() #me permite la conexión entre clases y tablas, nos permite ver si una clase padre está heredando:

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()