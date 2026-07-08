



from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.session import Base
from app.models.tag import post_tags


class Post(Base):
    __tablename__="posts"

    id:Mapped[int]= mapped_column(primary_key=True,index=True)
    title:Mapped[str] = mapped_column(String(200),nullable=False) # String  是一个字符串类型，最大长度为200
    content:Mapped[str]= mapped_column(Text,nullable=False) # Text  是一个文本类型，可以存储任意长度的文本
    owner_id:Mapped[int]= mapped_column(ForeignKey("users.id"),nullable=False,index=True) # ForeignKey  是一个外键类型，引用users表的id字段
    created_at:Mapped[datetime]= mapped_column(DateTime,default=datetime.now,nullable=False) # default  是一个默认值，用于设置创建时间，默认值为当前时间
    updated_at:Mapped[datetime]= mapped_column(DateTime,default=datetime.now,onupdate=datetime.now,nullable=False) # default  是一个默认值，用于设置更新时间，默认值为当前时间
    owner: Mapped["User"] = relationship("User") # relationship  是一个关系类型，用于定义与User表的关系关联
    is_delete:Mapped[bool]= mapped_column(default=False,nullable=False) 
    comments: Mapped[list["Comment"]] = relationship("Comment",back_populates="post")

    # 关联标签
    #注意：为了避免循环导入，relationship("Tag") 里用字符串，不要直接 import Tag。
    tags: Mapped[list["Tag"]] = relationship("Tag",secondary=post_tags,back_populates="posts",
)