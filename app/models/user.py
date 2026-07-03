# models 文件是为了让所有的模型对象都可以被应用对象包含到应用中，使它们生效，是为了创建数据库表结构。
#  schemas 文件是为了让所有的 Pydantic 模型对象都可以被应用对象包含到应用中，使它们生效，是为了创建数据验证和序列化的模型。
from datetime import datetime # 导入 datetime 类，用于处理日期时间数据

from sqlalchemy import  DateTime, Boolean,String # 导入 SQLAlchemy 的 Column、DateTime 和 Integer 类，用于定义数据库表的列和数据类型
from sqlalchemy.orm import Mapped, mapped_column # 导入 SQLAlchemy 的 Mapped、mapped_column 和 relationship 类，用于定义数据库表的映射关系和关联关系

from app.db.session import Base # 导入数据库会话的基类 Base，用于定义数据库模型类的基类

class User(Base):
    __tablename__="users" # 定义数据库表名为 "users"
    # 下面都是表的列定义
    id: Mapped[int] = mapped_column(primary_key=True, index=True) # 定义 id 列为主键primary_key，类型为整数，并创建索引
    username: Mapped[str] = mapped_column( String(255),unique=True, index=True,nullable=False) # 定义 username 列，类型为字符串，并创建索引,不允许为空,唯一,最大长度为255
    email:Mapped[str]=mapped_column(String(255),unique=True,index=True,nullable=False) # 定义 email 列，类型为字符串，并创建索引,不允许为空,唯一,最大长度为255
    hashed_password:Mapped[str]=mapped_column(String(255),nullable=False) # 定义 hashed_password 列，类型为字符串，不允许为空,最大长度为255
    is_active:Mapped[bool]=mapped_column(Boolean,default=True,nullable=False) # 定义 is_active 列，类型为布尔值，默认值为 True,不允许为空,默认值为 True,表示用户是激活的
    role:Mapped[str]= mapped_column(String(20),default="user",nullable=False) # 定义 role 列，类型为字符串，默认值为 "user",不允许为空,最大长度为20
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False) # 定义 created_at 列，类型为日期时间，默认值为当前时间，不允许为空
    
