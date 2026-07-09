import os
from dataclasses import dataclass
from dotenv import load_dotenv # load_dotenv用于加载环境变量文件

load_dotenv() # 加载环境变量文件

 # frozen=True表示数据类的实例是不可变的，一旦创建就不能被修改
@dataclass(frozen=True)
class Settings:
    app_name: str = os.getenv("APP_NAME","FastAPI Learn Demo") # 应用名称
    app_env: str = os.getenv("APP_ENV","local") # 应用环境
    debug:bool = os.getenv("DEBUG","true")=="true" # 是否开启调试模式
    api_v1_prefix: str = os.getenv("API_V1_PREFIX","/api/v1") # API版本前缀
    database_url:str=os.getenv("DATABASE_URL","postgresql+psycopg://postgres:postgres@localhost:5432/fastapi_learn_demo") # 数据库连接URL

    # JWT
    jwt_secret_key:str=os.getenv("JWT_SECRET_KEY","change-this-secret") # JWT 密钥，用于签名和验证 JWT 令牌。
    jwt_algorithm:str=os.getenv("JWT_ALGORITHM","HS256") # JWT 算法，用于签名和验证 JWT 令牌。
    access_token_expire_minutes:int=int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES","60")) # 访问令牌过期时间，单位为分钟。

    # scripts 创建管理员的信息
    admin_username:str=os.getenv("ADMIN_USERNAME","admin") # 管理员用户名
    admin_email:str=os.getenv("ADMIN_EMAIL","admin@example.com") # 管理员邮箱
    admin_password:str=os.getenv("ADMIN_PASSWORD","admin123456") # 管理员密码

    # 日志配置
    log_level:str=os.getenv("LOG_LEVEL","INFO") # 日志级别，默认INFO
settings=Settings() # 获取应用配置实例