"""Una "base de datos" en memoria: dos diccionarios {id: objeto}.

Se pierde al reiniciar la API. En el notebook 04_Extra_SQLAlchemy se sustituye por una base de datos real.
"""
from proyecto_blog.schemas.post import Post
from proyecto_blog.schemas.user import User


class DummyDatabase:
    users: dict[int, User] = {}
    posts: dict[int, Post] = {}


db = DummyDatabase()
