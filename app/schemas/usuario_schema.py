
from pydantic import BaseModel, EmailStr, ConfigDict


class UsuarioCreate(BaseModel):
    nombre: str
    correo: EmailStr
    password: str


class UsuarioUpdate(BaseModel):
    nombre: str
    correo: EmailStr
    password: str | None = None


class UsuarioResponse(BaseModel):
    id: int
    nombre: str
    correo: EmailStr

    model_config = ConfigDict(from_attributes=True)
