
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, get_db
from app.models.user import User
from app.schemas.auth import LoginRequest, TokenResponse
from app.schemas.user import UserRead
from app.services import auth_service

router=APIRouter()

@router.post("/login",response_model=TokenResponse)
async def login(login_in:LoginRequest,db:Session=Depends(get_db) ):
    return auth_service.login(db,login_in)


@router.get("/me",response_model=UserRead)
async def get_me(
        current_user:User = Depends(get_current_user)
    )->UserRead:
    return current_user

