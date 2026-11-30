
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database.conexion import get_db
from app.schemas.usuario_schema import (
    UsuarioCreate,
    UsuarioUpdate,
    UsuarioResponse
)
from app.services import usuario_service as service

router = APIRouter(
    prefix="/usuarios",
    tags=["Usuarios"]
)

@router.post(
    "/",
    response_model=UsuarioResponse,
    status_code=status.HTTP_201_CREATED
)
def crear_usuario(datos: UsuarioCreate, db: Session = Depends(get_db)):
    return service.crear_usuario(db, datos)

@router.get("/", response_model=list[UsuarioResponse])
def listar_usuarios(db: Session = Depends(get_db)):
    return service.obtener_usuarios(db)

@router.get("/{usuario_id}", response_model=UsuarioResponse)
def consultar_usuario(usuario_id: int, db: Session = Depends(get_db)):
    return service.obtener_usuario(db, usuario_id)

@router.put("/{usuario_id}", response_model=UsuarioResponse)
def modificar_usuario(
    usuario_id: int,
    datos: UsuarioUpdate,
    db: Session = Depends(get_db)
):
    return service.actualizar_usuario(db, usuario_id, datos)

@router.delete("/{usuario_id}")
def borrar_usuario(usuario_id: int, db: Session = Depends(get_db)):
    service.eliminar_usuario(db, usuario_id)

    return {
        "mensaje": "Usuario eliminado correctamente"
    }