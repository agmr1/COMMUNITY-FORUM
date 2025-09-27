from pydantic import BaseModel
from typing import Optional

class UserCreate(BaseModel):
    username: str
    email: str
    password: str

class ThreadCreate(BaseModel):
    title: str
    content: str
    author_id: int

class CommentCreate(BaseModel):
    thread_id: int
    content: str
    author_id: int
