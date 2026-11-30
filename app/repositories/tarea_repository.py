
from sqlalchemy.orm import Session
from app.models.tarea import Tarea

def crear_tarea(db: Session, datos):
    tarea = Tarea(**datos)
    db.add(tarea)
    db.commit()
    db.refresh(tarea)
    return tarea

def obtener_tareas(db: Session):
    return db.query(Tarea).all()

def obtener_tarea(db: Session, tarea_id: int):
    return db.query(Tarea).filter(
        Tarea.id == tarea_id
    ).first()

def filtrar_tareas(db: Session, estado: str):
    return db.query(Tarea).filter(
        Tarea.estado == estado
    ).all()

def actualizar_tarea(db: Session, tarea, datos):
    for campo, valor in datos.items():
        setattr(tarea, campo, valor)

    db.commit()
    db.refresh(tarea)
    return tarea

def eliminar_tarea(db: Session, tarea):
    db.delete(tarea)
    db.commit()
    return True