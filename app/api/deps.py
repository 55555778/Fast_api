from collections.abc import Generator # 导入 Generator 类型，用于定义生成器函数

from fastapi import Depends, HTTPException,status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
import jwt
from jwt import ExpiredSignatureError, InvalidTokenError

from sqlalchemy.orm import Session # 导入 Session 类，用于数据库会话管理
from app.db.session import SessionLocal
from app.models.user import User # 导入数据库会话的本地会话类 SessionLocal，用于创建数据库会话
from app.core.config import settings # 导入配置模块 settings，用于获取 JWT 相关的配置参数

def get_db()->Generator[Session, None, None]: # 定义一个生成器函数 get_db，用于获取数据库会话
    db = SessionLocal() # 创建一个数据库会话对象
    try:
        yield db # 使用 yield 关键字返回数据库会话对象，供依赖注入使用
    finally:
        db.close() # 在函数退出时关闭数据库会话，释放资源



# 定义一个依赖项 get_current_user，用于获取当前认证的用户 ， 主要用来 验证用户是否已认证
# 如果未认证，抛出 HTTPException 异常
# HTTPBearer 是 fastapi 提供的依赖项，用于验证 HTTP 认证头中的 Bearer 令牌
# auto_error=False 表示在认证失败时，不自动抛出 HTTPException 异常，而是返回 None 表示未认证

bearer_scheme = HTTPBearer(auto_error=False)
# 根据 token 获取当前认证的用户
def get_current_user(
        credentials:HTTPAuthorizationCredentials = Depends(bearer_scheme), # 从 HTTPAuthorizationCredentials 中获取认证信息
        db:Session = Depends(get_db)
    )->User:
    #    验证用户是否已认证,判断是否携带 token
    #    如果未认证，抛出 HTTPException 异常
        if credentials is None:
           raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="No authenticated 没有token",
                headers={"WWW-Authenticate":"Bearer"}, # 添加 WWW-Authenticate 头，提示客户端使用 Bearer 认证
            )
        # 从 HTTPAuthorizationCredentials 中提取 token
        token = credentials.credentials


    # 判断 token 是否有效
        try:
            #  验证 token 是否有效 jwt.decode 是 jwt 库提供的函数，用于解码 JWT 令牌
             payload=jwt.decode(
                  token,
                  settings.jwt_secret_key,
                  algorithms=[settings.jwt_algorithm],
             )

            #  验证 token 是否过期
        except ExpiredSignatureError:
             raise HTTPException(
                  status_code=status.HTTP_401_UNAUTHORIZED,
                  detail="Token expired 过期了" ,
                  headers={"WWW-Authenticate":"Bearer"}, # 添加 WWW-Authenticate 头，提示客户端使用 Bearer 认证
             )
        #  验证 token 是否有效
        except InvalidTokenError:
             raise HTTPException(
                  status_code=status.HTTP_401_UNAUTHORIZED,
                  detail="Invalid token 无效的token",
                  headers={"WWW-Authenticate":"Bearer"}, # 添加 WWW-Authenticate 头，提示客户端使用 Bearer 认证
             )
        
        # 从 payload 中提取用户 ID
        user_id = payload.get("sub")
        # 验证用户 ID 是否存在
        if user_id is None:
             raise HTTPException(
                  status_code=status.HTTP_401_UNAUTHORIZED,
                  detail="Invalid token",
                  headers={"WWW-Authenticate":"Bearer"}, # 添加 WWW-Authenticate 头，提示客户端使用 Bearer 认证
             )

        user = db.get(User, user_id)
        # 验证用户是否存在且是否激活
        if user is None or  not user.is_active:
             raise HTTPException(
                  status_code=status.HTTP_401_UNAUTHORIZED,
                  detail="User not found or inactive",
                  headers={"WWW-Authenticate":"Bearer"}, # 添加 WWW-Authenticate 头，提示客户端使用 Bearer 认证
             )


        return user