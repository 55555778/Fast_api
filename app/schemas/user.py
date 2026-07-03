
# Schema 就是类似于数据验证器的东西，它定义了数据的结构和类型。在 FastAPI 中，Schema 通常使用 Pydantic 模型来定义。Pydantic 是一个数据验证和设置管理的库，它允许你定义数据模型，并自动进行数据验证和转换。
# 在 FastAPI 中，Schema 的主要作用是：
# 1. 数据验证：当接收到请求数据时，FastAPI 会使用 Schema 验证数据是否符合定义的规则。
# 2. 数据转换：FastAPI 会自动将请求数据转换为定义的模型对象，方便后续的业务逻辑处理。

# 它与DTO（Data Transfer Object）类似，DTO 是一种设计模式，用于在不同层之间传输数据。Schema 可以看作是 DTO 的一种实现方式，它定义了数据的结构和类型，并提供了数据验证和转换的功能.


# BaseModel 是 Pydantic 提供的一个基类，用于定义数据模型。通过继承 BaseModel，你可以创建自定义的数据模型，并定义字段的类型和验证规则。BaseModel 提供了许多有用的功能，例如数据验证、数据转换、默认值设置等。

from datetime import datetime
from typing import Optional

from pydantic import BaseModel,EmailStr


class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str
    # role: str = "user" # 默认角色为 user  
# admin 通过 数据库操作 来添加 admin 角色
# docker compose exec postgres psql -U postgres -d fastapi_learn_demo -c "update users set role='admin' where username='admin';"

class UserRead(BaseModel):
    id: int
    username: str
    email: EmailStr
    is_active: bool
    created_at: datetime
    role: str
    # Config 类是 Pydantic 模型的配置类，用于定义模型的行为和属性。通过在模型中定义 Config 类，你可以自定义模型的配置，例如字段别名、数据验证规则、序列化和反序列化等。
    # 这里我们使用 from_attributes 属性，来允许从 ORM 对象中读取数据。
    # 当你从数据库查询数据时，通常会返回 ORM 对象，而不是直接返回模型对象。
    # 通过设置 from_attributes=True，你可以将 ORM 对象的字段值直接赋值给模型对象的字段，而不需要手动转换。
    #比如 你有一个 User ORM 对象，它有一个 username 字段，你可以直接将这个 ORM 对象传递给 UserRead 模型，模型会自动从 ORM 对象中读取 username 字段的值，并赋值给模型对象的 username 字段。
    class Config:
        from_attributes = True  



class UserUpdate(BaseModel):
    username: Optional[str]  = None
    email:  Optional[EmailStr] = None
    password:  Optional[str] = None
    role:   Optional[str]=None
   
   