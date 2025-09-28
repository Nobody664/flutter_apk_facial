from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.utils.responses import  error_response, success_response

from ..schemas import alumno
from ..crud import crud_usuarios
from ..database import get_db

router = APIRouter(prefix="/alumnos", tags=["Alumnos"])


@router.post("/", response_model=alumno.AlumnoOut)
def crear_alumno(alumno: alumno.AlumnoCreate, db: Session = Depends(get_db)):
    try:
        nuevo_alumno = crud_usuarios.create_alumno(db, alumno)
        return success_response(
            message="Alumno creado exitosamente",
            data={"id": nuevo_alumno.id, "nombre": nuevo_alumno.nombre, "apellido": nuevo_alumno.apellido, "grado": nuevo_alumno.grado, "seccion": nuevo_alumno.seccion, "sexo": nuevo_alumno.sexo, "rostro": nuevo_alumno.rostro},
            code=201
        )
    except Exception as e:
        return error_response(
            message="Error al crear el alumno",
            details=str(e),
            code=500
        )   

@router.get("/", response_model=list[alumno.AlumnoOut])
def leer_alumnos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    try:
        lista_alumnos = crud_usuarios.get_alumnos(db, skip=skip, limit=limit)
        return success_response(
            message="Lista de alumnos obtenida exitosamente",
            data=lista_alumnos,
            code=200    
        )
    except Exception as e:
        return error_response(
            message="Error al obtener la lista de alumnos",
            details=str(e),
            code=500
        )
    