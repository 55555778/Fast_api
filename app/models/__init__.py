# 这一步的作用是：以后导入 app.models 时，能顺带加载 User 模型。
from app.models.user import User

__all__ = ["User"]