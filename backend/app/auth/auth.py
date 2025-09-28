# routes/auth.py
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from ..database import get_db
from ..crud import crud_usuarios    
from ..auth import jwt_handler
router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = crud_usuarios.get_usuario_by_email(db, email=form_data.username)
    if not user or not jwt_handler.verify_password(form_data.password, user.password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Credenciales inválidas")
    
    access_token = jwt_handler.create_access_token({"sub": user.email})
    return {"access_token": access_token, "token_type": "bearer"}
