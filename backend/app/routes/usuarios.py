from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from app.utils.responses import error_response, success_response

from ..schemas import usuarios
from ..crud import crud_usuarios
from ..database import get_db

router = APIRouter(prefix="/usuarios", tags=["Usuarios"])

#Crear un nuevo usuario
@router.post("/",summary="Crear un nuevo usuario", response_model=usuarios.UsuarioOut)
def crear_usuario(usuario: usuarios.UsuarioCreate, db: Session = Depends(get_db)):
    try:
        nuevo_usuario = crud_usuarios.create_usuario(db, usuario)
        return success_response(
            message = "Usuario creado exitosamente", 
            data= {"id": nuevo_usuario.id, "username": nuevo_usuario.username, "email": nuevo_usuario.email},
            code=201
        )
    except Exception as e:
        return error_response(message=f"No se pudo crear el usuario: {str(e)}", code=400)

# Listar los usuarios
@router.get("/usuarios/", response_model=List[usuarios.UsuarioOut])
def leer_usuarios(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    try:
        usuarios = crud_usuarios.get_usuarios(db, skip=skip, limit=limit)
        return success_response(
            message = "Usuarios obtenidos exitosamente", 
            data=usuarios,
            code=200
        )
    except Exception as e:
        return error_response(message=f"No se pudo obtener los usuarios: {str(e)}", code=400)

# Eliminar un usuario por ID
@router.delete("/{usuario_id}", response_model=usuarios.UsuarioOut)
def eliminar_usuario(usuario_id: int, db: Session = Depends(get_db)):
    try:
        usuario_eliminado = crud_usuarios.delete_usuario(db, usuario_id)
        if usuario_eliminado is None:
            return error_response(message="Usuario no encontrado", code=404)
        return success_response(
            message = "Usuario eliminado exitosamente", 
            data={"id": usuario_eliminado.id, "username": usuario_eliminado.username, "email": usuario_eliminado.email},
            code=200
        )
    except Exception as e:
        return error_response(message=f"No se pudo eliminar el usuario: {str(e)}", code=400)

# Actualizar un usuario por ID
@router.put("/{usuario_id}", response_model=usuarios.UsuarioUpdate)
def actualizar_usuario(usuario_id: int, usuario: usuarios.UsuarioUpdate, db: Session = Depends(get_db)):
    try:
        usuario_actualizado = crud_usuarios.update_usuario(db, usuario_id, usuario)
        if usuario_actualizado is None:
            return error_response(message="Usuario no encontrado", code=404)
        return success_response(
            message = "Usuario actualizado exitosamente", 
            data={"id": usuario_actualizado.id, "username": usuario_actualizado.username, "email": usuario_actualizado.email},
            code=200
        )
    except Exception as e:
        return error_response(message=f"No se pudo actualizar el usuario: {str(e)}", code=400)