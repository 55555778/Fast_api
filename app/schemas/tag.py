


from datetime import datetime

from pydantic import BaseModel, Field




class TagCreate(BaseModel):
    name:str= Field(min_length=1, max_length=50)


class TagRead(BaseModel):
    id:int
    name:str
    created_at:datetime
    class Config:
        from_attributes = True


class TagUpload(BaseModel):
    name:str

class TagListItem (BaseModel):
    items:list[TagRead]
    size:int
    total:int
    page:int



