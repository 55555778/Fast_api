import logging

from fastapi import HTTPException,status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.security import create_access_token, verify_password
from app.models.user import User
from app.schemas.auth import LoginRequest, TokenResponse

logger = logging.getLogger(__name__)

def login(db:Session,login_in:LoginRequest)->TokenResponse:
    user= db.scalar(
        select(User).where(
            User.username==login_in.username,
            User.is_active.is_(True) # 只查询激活的用户 is_ 的用法 是 sqlalchemy 提供的，用于查询字段是否为 True 或 False
        )
    )

    # 验证密码 是否正确 ，且用户 是否存在
    if user is None or not verify_password(login_in.password, user.hashed_password):
        logger.warning("Login failed: user name = %s", login_in.username)
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password"
        )
    
    access_token = create_access_token(subject=str(user.id))
    logger.info("Login success: username=%s,user_id = %s", user.username,user.id)
    return TokenResponse(access_token=access_token)