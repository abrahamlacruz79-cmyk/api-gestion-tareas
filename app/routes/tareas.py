
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database.conexion import get_db
from app.schemas.tarea_schema import (
    TareaCreate,
    TareaUpdate,
    TareaResponse
)
from app.services import tarea_service as service

router = APIRouter(
    prefix="/tareas",
    tags=["Tareas"]
)

@router.post(
    "/",
    response_model=TareaResponse,
    status_code=status.HTTP_201_CREATED
)
def crear_tarea(datos: TareaCreate, db: Session = Depends(get_db)):
    return service.crear_tarea(db, datos)

@router.get("/", response_model=list[TareaResponse])
def listar_tareas(db: Session = Depends(get_db)):
    return service.obtener_tareas(db)

@router.get("/estado/{estado}", response_model=list[TareaResponse])
def buscar_por_estado(estado: str, db: Session = Depends(get_db)):
    estados_validos = ["pendiente", "en proceso", "finalizada"]

    if estado not in estados_validos:
        from fastapi import HTTPException
        raise HTTPException(
            status_code=400,
            detail="Estado no válido"
        )

    return service.filtrar_tareas(db, estado)

@router.get("/{tarea_id}", response_model=TareaResponse)
def consultar_tarea(tarea_id: int, db: Session = Depends(get_db)):
    return service.obtener_tarea(db, tarea_id)

@router.put("/{tarea_id}", response_model=TareaResponse)
def modificar_tarea(
    tarea_id: int,
    datos: TareaUpdate,
    db: Session = Depends(get_db)
):
    return service.actualizar_tarea(db, tarea_id, datos)

@router.delete("/{tarea_id}")
def borrar_tarea(tarea_id: int, db: Session = Depends(get_db)):
    service.eliminar_tarea(db, tarea_id)

    return {
        "mensaje": "Tarea eliminada correctamente"
    }