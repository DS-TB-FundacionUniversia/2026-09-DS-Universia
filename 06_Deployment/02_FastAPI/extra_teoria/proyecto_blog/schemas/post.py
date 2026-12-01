from pydantic import BaseModel


class PostCreate(BaseModel):
    """Lo que envía el cliente para crear un post (sin id: lo asigna la API)."""
    user: int  # id del usuario autor del post
    title: str


class Post(PostCreate):
    """Un post tal y como se guarda y se devuelve."""
    id: int
