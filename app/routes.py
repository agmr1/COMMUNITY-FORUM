from fastapi import APIRouter, Depends, Form, Request
from sqlmodel import Session
from fastapi.templating import Jinja2Templates
from .database import get_session
from . import crud, models

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")

# Register user
@router.post("/register")
def register(username: str = Form(...), email: str = Form(...), password: str = Form(...), session: Session = Depends(get_session)):
    user = models.User(username=username, email=email)
    return crud.create_user(session, user, password)

# Login (simplified)
@router.post("/login")
def login(username: str = Form(...), password: str = Form(...), session: Session = Depends(get_session)):
    user = crud.authenticate_user(session, username, password)
    return {"status": "success" if user else "failed"}

# Create Thread
@router.post("/threads")
def create_thread(title: str = Form(...), content: str = Form(...), author_id: int = Form(...), session: Session = Depends(get_session)):
    thread = models.Thread(title=title, content=content, author_id=author_id)
    return crud.create_thread(session, thread)

# Create Comment
@router.post("/comments")
def create_comment(thread_id: int = Form(...), content: str = Form(...), author_id: int = Form(...), session: Session = Depends(get_session)):
    comment = models.Comment(thread_id=thread_id, content=content, author_id=author_id)
    return crud.create_comment(session, comment)

# Forum Pages
@router.get("/")
def index(request: Request, session: Session = Depends(get_session)):
    threads = crud.list_threads(session)
    return templates.TemplateResponse("index.html", {"request": request, "threads": threads})

@router.get("/thread/{thread_id}")
def thread_detail(request: Request, thread_id: int, session: Session = Depends(get_session)):
    thread = crud.get_thread(session, thread_id)
    comments = crud.list_comments(session, thread_id)
    return templates.TemplateResponse("thread.html", {"request": request, "thread": thread, "comments": comments})
