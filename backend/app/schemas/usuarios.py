from pydantic import BaseModel, EmailStr

# Usuario
class UsuarioBase(BaseModel):
    username: str
    email: EmailStr

class UsuarioCreate(UsuarioBase):
    username: str
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class UsuarioOut(UsuarioBase):
    id: int
    class Config:
        from_mode = True

class UsuarioUpdate(BaseModel):
    username: str | None = None
    email: EmailStr | None = None
    password: str | None = None
    class Config:
        from_mode = True    

