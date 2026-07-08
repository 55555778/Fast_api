from datetime import datetime
from typing import Optional

from pydantic import BaseModel

from app.schemas.post import PostRead
from app.schemas.user import UserRead


class CommentCreate(BaseModel):
    content:str
    post_id:int
  



class CommentRead(BaseModel):
    id:int
    content:str
    post_id:int
    owner_id:int
    created_at:datetime
    updated_at:datetime
    owner:UserRead
    post:PostRead

    class Config:
        from_attributes = True

    # class Config 这个配置是为了 让CommentRead模型的字段值能够从Comment模型中获取到，而不是从CommentCreate模型中获取到
    #  from_attributes = True 可以 让CommentRead模型的字段值能够从Comment模型中获取到，而不是从CommentCreate模型中获取到，
    #  这样就可以在返回CommentRead模型的实例时，直接使用Comment模型的字段值，而不是从CommentCreate模型中获取到的字段值。


class ListCommentItem(BaseModel):
    id:int
    content:str
    post_id:int
    owner_id:int
    created_at:datetime
    updated_at:datetime
    class Config:
        from_attributes = True



class CommentUpdate(BaseModel):
    content: Optional[str] = None


class CommentListResponse(BaseModel):
    items: list[ListCommentItem]
    total: int
    page: int
    size: int
