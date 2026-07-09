from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field

from app.schemas.tag import TagRead
from app.schemas.user import UserRead


class PostCreate(BaseModel):
    title:str = Field(min_length=1, max_length=200)
    content:str=Field(min_length=1 )


class PostUpdate(BaseModel):
    # id:int
    title:Optional[str]=Field(default=None, min_length=1, max_length=200)
    content:Optional[str]=Field(default=None,min_length=1)


class PostRead(BaseModel):
    id:int
    title:str
    content:str
    created_at:datetime
    updated_at:datetime
    owner:UserRead
    tags: list[TagRead] = []



# 配置PostRead模型，使from_attributes=True
    class Config:
        from_attributes=True


class PostListResponse(BaseModel):
    items: list[PostRead]
    total: int
    page: int
    size: int

