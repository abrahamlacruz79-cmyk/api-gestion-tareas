
from app.database.conexion import Base, engine

# Importar los modelos
from app.models.usuario import Usuario
from app.models.tarea import Tarea

# Crear las tablas en PostgreSQL
Base.metadata.create_all(bind=engine)

print("Tablas creadas correctamente en Neon")
