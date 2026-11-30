
from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.repositories import tarea_repository as repo

def crear_tarea(db: Session, datos):
    return repo.crear_tarea(
        db,
        datos.model_dump()
    )

def obtener_tareas(db: Session):
    return repo.obtener_tareas(db)

def obtener_tarea(db: Session, tarea_id: int):
    tarea = repo.obtener_tarea(db, tarea_id)

    if not tarea:
        raise HTTPException(
            status_code=404,
            detail="Tarea no encontrada"
        )

    return tarea

def filtrar_tareas(db: Session, estado: str):
    return repo.filtrar_tareas(db, estado)

def actualizar_tarea(db: Session, tarea_id: int, datos):
    tarea = obtener_tarea(db, tarea_id)

    cambios = datos.model_dump()

    return repo.actualizar_tarea(
        db,
        tarea,
        cambios
    )

def eliminar_tarea(db: Session, tarea_id: int):
    tarea = obtener_tarea(db, tarea_id)
    return repo.eliminar_tarea(db, tarea)