from sqlalchemy import create_engine # 创建数据库引擎
from sqlalchemy.orm import DeclarativeBase, sessionmaker # 导入声明性基类和会话工厂

from app.core.config import settings # 导入配置文件中的设置


engine = create_engine(settings.database_url) # 创建数据库引擎

# 创建一个数据库引擎对象，用于与数据库进行交互。数据库连接URL从配置文件中获取。
SessionLocal = sessionmaker(
    bind=engine, # 绑定数据库引擎
    autoflush=False, # 在执行查询前，不自动把当前 session 里还没提交的改动同步到数据库。
    autocommit=False, # 自动提交事务，设置为False表示不会在每次查询后自动提交事务

)

class Base(DeclarativeBase):
    pass # 声明性基类，用于定义数据库模型类的基类