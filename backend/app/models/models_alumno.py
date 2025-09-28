from sqlalchemy import Column, Integer, String, Text
from ..database import Base

class Alumno(Base):
    __tablename__ = "alumnos"
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100))
    apellido = Column(String(100))
    grado = Column(String(50))
    seccion = Column(String(50))
    sexo = Column(String(10))
    rostro = Column(Text)  # Puede ser base64 o ruta a archivo
