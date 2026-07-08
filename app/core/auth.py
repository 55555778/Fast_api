from fastapi import HTTPException,status

from app.models.user import User


def ensure_sefl_or_admin(current_user:User,user_id:int)->None:
    # 确保当前用户是目标用户
    # 如果当前用户是管理员，直接返回
    if current_user.role == "admin":
        return 
    
    # 如果当前用户不是管理员，且不是目标用户，抛出异常
    if current_user.id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Permission denied"
        )

def ensure_admin(current_user:User)->None:
    if current_user.role!="admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin permission required",
        )



def ensure_owner_or_admin(current_user:User,owner_id:int)->None:
    if current_user.role=="admin":
      return
    if current_user.id != owner_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Permission denied"
        )

