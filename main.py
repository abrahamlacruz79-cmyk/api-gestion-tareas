
from fastapi import FastAPI

from app.routes import usuarios, tareas
from app.database.conexion import Base, engine

# Crear las tablas si todavía no existen
Base.metadata.create_all(bind=engine)

# Crear aplicación
app = FastAPI(
    title="API de Gestión de Tareas",
    description="API REST para administrar usuarios y tareas",
    version="1.0.0"
)

# Registrar rutas
app.include_router(usuarios.router)
app.include_router(tareas.router)

@app.get("/")
def inicio():
    return {
        "mensaje": "Bienvenido a la API de Gestión de Tareas",
        "estado": "Funcionando correctamente"
    }