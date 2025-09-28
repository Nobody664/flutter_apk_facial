# Alumno schemas
from pydantic import BaseModel

class AlumnoBase(BaseModel):
    nombre: str
    apellido: str
    grado: str
    seccion: str
    sexo: str
    rostro: str

class AlumnoCreate(AlumnoBase):
    pass

class AlumnoOut(AlumnoBase):
    id: int
    class Config:
        from_mode = True

class AlumnoUpdate(BaseModel):
    nombre: str | None = None
    apellido: str | None = None
    grado: str | None = None
    seccion: str | None = None
    sexo: str | None = None
    rostro: str | None = None
    class Config:
        from_mode = True