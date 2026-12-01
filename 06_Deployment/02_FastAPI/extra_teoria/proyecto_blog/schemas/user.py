from pydantic import BaseModel, EmailStr


class UserCreate(BaseModel):
    """Lo que envía el cliente para crear un usuario (sin id: lo asigna la API)."""
    email: EmailStr


class User(UserCreate):
    """Un usuario tal y como se guarda y se devuelve."""
    id: int
