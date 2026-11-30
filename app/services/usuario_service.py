
from sqlalchemy.orm import Session
from fastapi import HTTPException
from passlib.context import CryptContext

from app.repositories import usuario_repository as repo

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

def crear_usuario(db: Session, datos):
    if repo.obtener_por_correo(db, datos.correo):
        raise HTTPException(
            status_code=400,
            detail="El correo ya está registrado"
        )

    usuario = {
        "nombre": datos.nombre,
        "correo": datos.correo,
        "password_hash": pwd_context.hash(datos.password)
    }

    return repo.crear_usuario(db, usuario)

def obtener_usuarios(db: Session):
    return repo.obtener_usuarios(db)

def obtener_usuario(db: Session, usuario_id: int):
    usuario = repo.obtener_usuario(db, usuario_id)

    if not usuario:
        raise HTTPException(
            status_code=404,
            detail="Usuario no encontrado"
        )

    return usuario

def actualizar_usuario(db: Session, usuario_id: int, datos):
    usuario = obtener_usuario(db, usuario_id)

    if repo.obtener_por_correo(db, datos.correo):
        existente = repo.obtener_por_correo(db, datos.correo)

        if existente.id != usuario_id:
            raise HTTPException(
                status_code=400,
                detail="El correo ya pertenece a otro usuario"
            )

    cambios = {
        "nombre": datos.nombre,
        "correo": datos.correo
    }

    if datos.password:
        cambios["password_hash"] = pwd_context.hash(
            datos.password
        )

    return repo.actualizar_usuario(db, usuario, cambios)

def eliminar_usuario(db: Session, usuario_id: int):
    usuario = obtener_usuario(db, usuario_id)
    return repo.eliminar_usuario(db, usuario)