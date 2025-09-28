from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from app.utils.responses import error_response, success_response

from ..schemas import alumno  
from ..crud import crud_usuarios
from ..database import get_db

router = APIRouter(prefix="/reportes", tags=["Reportes"])


@router.get("/alumnos/", response_model=List[alumno.AlumnoOut])
def reporte_alumnos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    try:
        alumnos = crud_usuarios.get_alumnos(db, skip=skip, limit=limit)
        return success_response(
            message="Reporte de alumnos generado correctamente",
            data=[{"id": a.id, "nombre": a.nombre, "apellido": a.apellido} for a in alumnos],
            code=200
        )
    except Exception as e:
        return error_response(
            message=f"No se pudo generar el reporte: {str(e)}", 
            code=500)
    