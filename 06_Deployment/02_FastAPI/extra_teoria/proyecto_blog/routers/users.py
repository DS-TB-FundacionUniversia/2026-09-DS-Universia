from fastapi import APIRouter, HTTPException, status

from proyecto_blog.db import db
from proyecto_blog.schemas.user import User, UserCreate

router = APIRouter()


@router.get("/")
async def list_users() -> list[User]:
    return list(db.users.values())


@router.get("/{id}")
async def get_user(id: int) -> User:
    if id not in db.users:
        raise HTTPException(status.HTTP_404_NOT_FOUND)
    return db.users[id]


@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_user(user_create: UserCreate) -> User:
    new_id = max(db.users.keys(), default=0) + 1
    user = User(id=new_id, **user_create.model_dump())
    db.users[new_id] = user
    return user


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(id: int) -> None:
    if db.users.pop(id, None) is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND)
