

from fastapi import APIRouter, Depends, Path
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, get_db
from app.core.auth import ensure_admin, ensure_self_or_admin
from app.models.user import User
from app.schemas.user import UserCreate, UserRead, UserUpdate
from app.services import user_service


router = APIRouter() # 创建一个 APIRouter 实例，用于定义路由,一组接口的集合




@router.get("",response_model=list[UserRead]) # 获取所有用户，返回用户列表，并设置响应模型为 UserRead 的列表
async def get_users(db: Session = Depends(get_db),current_user:User = Depends(get_current_user)): # 依赖注入数据库会话对象:

    ensure_admin(current_user)
    return  user_service.get_users(db) # 调用 getUsers 函数获取所有用户对象，并返回用户列表


@router.post("",response_model=UserRead,status_code=201) # 创建一个新用户，返回新创建的用户对象，并设置响应状态码为201
async def create_user(user_in:UserCreate,
                      db:Session=Depends(get_db)):
    return user_service.create_user(user_in,db)



@router.get("/{user_id}",response_model=UserRead) # 获取指定用户，返回用户对象，并设置响应模型为 UserRead
async def get_user(user_id:int = Path(...,ge=1),db:Session=Depends(get_db),current_user:User = Depends(get_current_user)): 
    # 确保当前用户是目标用户
    ensure_self_or_admin(current_user,user_id)
    return user_service.get_user_id(user_id,db)




@router.delete("/{user_id}",status_code=204) # 删除指定用户，返回状态码204
async def delete_user(user_id:int=Path(...,ge=1),db:Session=Depends(get_db),current_user:User = Depends(get_current_user)): 
    ensure_self_or_admin(current_user,user_id)
    # 删除用户 
    user_service.delete_user(user_id,db)



@router.patch("/{user_id}",response_model=UserRead) # 更新指定用户，返回更新后的用户对象，并设置响应模型为 UserRead
async def update_user(user_in:UserUpdate,user_id:int=Path(...,ge=1),db:Session=Depends(get_db),current_user:User = Depends(get_current_user)): 
    ensure_self_or_admin(current_user,user_id)
    return user_service.update_user(user_id,user_in,db)


