from fastapi import HTTPException,status
from sqlalchemy import or_, select
from sqlalchemy.orm import Session

from app.core.security import get_password_hash
from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate


def get_users(db:Session)->list[User]:
    result = db.execute(select(User).where(User.is_active.is_(True))) # 查询数据库中所有激活的用户对象
    return list(result.scalars().all()) # 获取所有用户对象
   

def create_user(user_in:UserCreate,db:Session)->User:
        existing_user=db.scalar( # 查询数据库中是否存在相同 email 或 username 的用户
        select(User).where( # 查询条件为 email 或 username 相同
            # 说明：这里使用 or_ 运算符，表示查询 email 或 username 相同的用户
            or_(User.email==user_in.email,
                User.username==user_in.username
                )
        )
    )

        if existing_user is not None: # 如果已存在用户，则抛出异常
            raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="User with this email or username already exists"
        )


        user=User(
            role=user_in.role or "user",
            email=user_in.email,
            username=user_in.username,
            hashed_password=get_password_hash(user_in.password) # 对用户输入的密码进行哈希
    )
        db.add(user) # 将新用户对象添加到数据库会话中
        db.commit() # 提交数据库会话，将新用户保存到数据库中
        db.refresh(user) # 刷新用户对象，从数据库中获取最新的数据
        return user # 返回新创建的用户对象

def get_user_id(user_id:int,db:Session)->User:
        user = db.get(User,user_id) # 根据用户 ID 查询数据库中的用户对象
        if user is None or user.is_active == False:
            raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
        return user # 返回指定用户对象


def delete_user(user_id:int,db:Session)->None:  
    user = db.get(User,user_id) # 根据用户 ID 查询数据库中的用户对象
    if user is None or user.is_active == False:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    # db.delete(user) # 删除指定用户对象
    user.is_active = False # 将用户对象的 is_active 属性设置为 False，表示用户已被删除,软删除
    db.commit() # 提交数据库会话，将删除操作保存到数据库中
    return None # 返回空响应

def update_user(user_id: int, user_in: UserUpdate, db: Session) -> User:
    user = db.get(User, user_id)

    if user is None or not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )

    if user_in.email is not None or user_in.username is not None:
        existing_user = db.scalar(
            select(User).where(
                User.id != user_id,
                or_(
                    User.email == user_in.email,
                    User.username == user_in.username,
                ),
            )
        )

        if existing_user is not None:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="User with this email or username already exists",
            )

    if user_in.email is not None:
        user.email = user_in.email

    if user_in.username is not None:
        user.username = user_in.username

    if user_in.password is not None:
        user.hashed_password = get_password_hash(user_in.password)

    db.commit()
    db.refresh(user)

    return user