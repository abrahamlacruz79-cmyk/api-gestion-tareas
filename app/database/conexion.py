
import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

# Cargar las variables del archivo .env
load_dotenv()

# Obtener la URL de conexión
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("No se encontró DATABASE_URL en el archivo .env")

DATABASE_URL = DATABASE_URL.replace(
    "postgresql+psycopg://",
    "postgresql+psycopg2://",
    1
)

# Crear conexión con PostgreSQL
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True
)

# Crear sesiones para trabajar con la base de datos
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Clase base para los modelos
class Base(DeclarativeBase):
    pass

# Función para obtener la conexión
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()