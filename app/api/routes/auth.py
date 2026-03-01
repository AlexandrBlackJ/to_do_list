from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.user import User
from app.services.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["authentication"])


@router.post("/register", response_model=User, status_code=status.HTTP_201_CREATED)
def register(user_data: User, db: Session = Depends(get_db)):
    return AuthService.register(db, user_data)


@router.post("/login", response_model=Token)
def login(login_data: User, db: Session = Depends(get_db)):
    return AuthService.login(db, login_data)
