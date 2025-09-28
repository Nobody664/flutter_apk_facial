# === Alumnos ===
from sqlalchemy.orm import Session
from ..models import models_usuarios
from ..schemas import alumno


# Crear un nuevo alumno
def create_alumno(db: Session, alumno: alumno.AlumnoCreate):
    db_alumno = models_usuarios.Alumno(
        nombre=alumno.nombre,
        apellido=alumno.apellido,
        grado=alumno.grado,
        seccion=alumno.seccion,
        sexo=alumno.sexo,
        rostro=alumno.rostro
    )
    db.add(db_alumno)
    db.commit()
    db.refresh(db_alumno)
    return db_alumno

# Obtener todos los alumnos
def get_alumnos(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models_usuarios.Alumno).offset(skip).limit(limit).all()