from fastapi import APIRouter, HTTPException, status

from proyecto_blog.db import db
from proyecto_blog.schemas.post import Post, PostCreate

router = APIRouter()


@router.get("/")
async def list_posts() -> list[Post]:
    return list(db.posts.values())


@router.get("/{id}")
async def get_post(id: int) -> Post:
    if id not in db.posts:
        raise HTTPException(status.HTTP_404_NOT_FOUND)
    return db.posts[id]


@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_post(post_create: PostCreate) -> Post:
    if post_create.user not in db.users:
        raise HTTPException(
            status.HTTP_400_BAD_REQUEST,
            detail=f"User with id {post_create.user} doesn't exist.",
        )
    new_id = max(db.posts.keys(), default=0) + 1
    post = Post(id=new_id, **post_create.model_dump())
    db.posts[new_id] = post
    return post


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_post(id: int) -> None:
    if db.posts.pop(id, None) is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND)
