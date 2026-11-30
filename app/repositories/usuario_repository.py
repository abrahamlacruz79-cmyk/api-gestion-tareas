
from sqlalchemy.orm import Session
from app.models.usuario import Usuario


def crear_usuario(db: Session, datos):
    usuario = Usuario(**datos)
    db.add(usuario)
    db.commit()
    db.refresh(usuario)
    return usuario


def obtener_usuarios(db: Session):
    return db.query(Usuario).all()


def obtener_usuario(db: Session, usuario_id: int):
    return db.query(Usuario).filter(
        Usuario.id == usuario_id
    ).first()


def obtener_por_correo(db: Session, correo: str):
    return db.query(Usuario).filter(
        Usuario.correo == correo
    ).first()


def actualizar_usuario(db: Session, usuario, datos):
    for campo, valor in datos.items():
        setattr(usuario, campo, valor)

    db.commit()
    db.refresh(usuario)
    return usuario


def eliminar_usuario(db: Session, usuario):
    db.delete(usuario)
    db.commit()
    return True
