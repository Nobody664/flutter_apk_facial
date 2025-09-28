from sqlalchemy.orm import Session
from passlib.context import CryptContext
from ..models import models_usuarios
from ..schemas import usuarios

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# === Usuarios ===
def create_usuario(db: Session, usuario: usuarios.UsuarioCreate):
    hashed_pw = pwd_context.hash(usuario.password)
    db_usuario = models_usuarios.Usuario(
        username=usuario.username,
        email=usuario.email,
        password=hashed_pw
    )
    db.add(db_usuario)
    db.commit()
    db.refresh(db_usuario)
    return db_usuario

def get_usuario_by_email(db: Session, email: str):
    return db.query(models_usuarios.Usuario).filter(models_usuarios.Usuario.email == email).first() 
