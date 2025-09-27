from sqlmodel import Session, select
from . import models
from passlib.hash import bcrypt

# User
def create_user(session: Session, user: models.User, password: str):
    user.hashed_password = bcrypt.hash(password)
    session.add(user)
    session.commit()
    session.refresh(user)
    return user

def authenticate_user(session: Session, username: str, password: str):
    user = session.exec(select(models.User).where(models.User.username==username)).first()
    if user and bcrypt.verify(password, user.hashed_password):
        return user
    return None

def list_users(session: Session):
    return session.exec(select(models.User)).all()

# Thread
def create_thread(session: Session, thread: models.Thread):
    session.add(thread)
    session.commit()
    session.refresh(thread)
    return thread

def list_threads(session: Session):
    return session.exec(select(models.Thread)).all()

def get_thread(session: Session, thread_id: int):
    return session.get(models.Thread, thread_id)

# Comment
def create_comment(session: Session, comment: models.Comment):
    session.add(comment)
    session.commit()
    session.refresh(comment)
    return comment

def list_comments(session: Session, thread_id: int):
    return session.exec(select(models.Comment).where(models.Comment.thread_id==thread_id)).all()
