from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field

from app.schemas.post import PostRead
from app.schemas.user import UserRead


class CommentCreate(BaseModel):
    content:str= Field(min_length=1,max_length=1000)
    post_id:int=Field(ge=1)
  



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
    content: Optional[str] = Field(default=None,min_length=1,max_length=1000)


class CommentListResponse(BaseModel):
    items: list[ListCommentItem]
    total: int
    page: int
    size: int
