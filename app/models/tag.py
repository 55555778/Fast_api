


from datetime import datetime

from sqlalchemy import Column, DateTime, ForeignKey, String, Table
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.session import Base


# 标签关联表
post_tags = Table(
    "post_tags",
    Base.metadata, # 关联表的元数据，与 Base.metadata 关联
    # 关联 Post 表的 id 字段，主键 , ForeignKey 关联 posts 表的 id 字段
    Column("post_id", ForeignKey("posts.id"), primary_key=True), 
    # 关联 Tag 表的 id 字段，主键
    Column("tag_id", ForeignKey("tags.id"), primary_key=True),
)


class Tag(Base):
    __tablename__="tags"
    id:Mapped[int] = mapped_column(primary_key=True,autoincrement=True)
    name:Mapped[str] = mapped_column(String(255),unique=True,nullable=False,index=True)  # index 是为了 快速查询
    created_at:Mapped[datetime] = mapped_column(DateTime,default=datetime.now,nullable=False)
    is_delete:Mapped[bool]=mapped_column(default=False,nullable=False)
    
    posts:Mapped[list["Post"]]=relationship(
        "Post",
        secondary=post_tags, # 关联表,Tag 和 Post 不是直接一对多，而是通过 post_tags 中间表关联
        back_populates="tags"
    )



