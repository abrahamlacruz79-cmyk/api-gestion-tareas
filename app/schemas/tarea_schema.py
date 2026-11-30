
from datetime import datetime
from typing import Literal
from pydantic import BaseModel, ConfigDict


EstadoTarea = Literal[
    "pendiente",
    "en proceso",
    "finalizada"
]


class TareaCreate(BaseModel):
    titulo: str
    descripcion: str | None = None
    estado: EstadoTarea = "pendiente"


class TareaUpdate(BaseModel):
    titulo: str
    descripcion: str | None = None
    estado: EstadoTarea


class TareaResponse(BaseModel):
    id: int
    titulo: str
    descripcion: str | None
    fecha_creacion: datetime
    estado: EstadoTarea

    model_config = ConfigDict(from_attributes=True)
