# 这一步的作用是：以后导入 app.models 时，能顺带加载 User 模型。
from app.models.user import User
from app.models.post import Post
from app.models.comment import Comment
from app.models.tag import Tag

__all__ = ["User","Post","Comment","Tag"]
