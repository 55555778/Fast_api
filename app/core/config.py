from functools import lru_cache # lru_cache是一个装饰器，用于缓存函数的返回值，以提高性能
import os
from dataclasses import dataclass
from dotenv import load_dotenv # load_dotenv用于加载环境变量文件

load_dotenv() # 加载环境变量文件

 # frozen=True表示数据类的实例是不可变的，一旦创建就不能被修改
@dataclass(frozen=True)
class Settings:
    app_name: str = os.getenv("APP_NAME","FastAPI Learn Demo") # 应用名称
    app_env: str = os.getenv("APP_ENV","local") # 应用环境
    debug:bool = os.getenv("DEBUG","True")=="True" # 是否开启调试模式
    api_v1_prefix: str = os.getenv("API_V1_PREFIX","/api/v1") # API版本前缀


settings=Settings() # 获取应用配置实例