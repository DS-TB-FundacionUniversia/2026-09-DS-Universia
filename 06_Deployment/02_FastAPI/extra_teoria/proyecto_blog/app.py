"""Proyecto de ejemplo: una API de usuarios y posts organizada con routers.

Arráncala desde la carpeta teoria con:
    fastapi dev proyecto_blog/app.py
"""
from fastapi import FastAPI

from proyecto_blog.routers.posts import router as posts_router
from proyecto_blog.routers.users import router as users_router

app = FastAPI()

app.include_router(posts_router, prefix="/posts", tags=["posts"])
app.include_router(users_router, prefix="/users", tags=["users"])
