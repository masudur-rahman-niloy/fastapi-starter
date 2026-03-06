from app.models.user import User
from fastapi import APIRouter
from app.core.config import settings
from app.core.db import SessionDep
from sqlmodel import select

router = APIRouter()


@router.get("/")
def get_users(session: SessionDep, limit: int = 2, offset: int = 0):
    users = session.exec(select(User).offset(offset).limit(limit)).all()
    return {"message": "List of users", "users": users}

