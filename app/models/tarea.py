
from sqlalchemy import Column, Integer, String, Text, DateTime
from datetime import datetime, timezone
from app.database.conexion import Base


class Tarea(Base):
    __tablename__ = "tareas"

    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String(150), nullable=False)
    descripcion = Column(Text, nullable=True)
    fecha_creacion = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )
    estado = Column(String(30), default="pendiente", nullable=False)
