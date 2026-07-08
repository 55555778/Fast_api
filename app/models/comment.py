
from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.session import Base



class Comment(Base):
    __tablename__="comments"
    id:Mapped[int]=mapped_column(primary_key=True,index=True)
    content:Mapped[str]=mapped_column(Text,nullable=False)
    owner_id:Mapped[int]=mapped_column(ForeignKey("users.id"),nullable=False)
    post_id:Mapped[int]=mapped_column(ForeignKey("posts.id"),nullable=False)
    created_at:Mapped[datetime]=mapped_column(DateTime,default=datetime.now,nullable=False)
    updated_at:Mapped[datetime]=mapped_column(DateTime,default=datetime.now,onupdate=datetime.now,nullable=False)
    owner:Mapped["User"]=relationship("User")
    post:Mapped["Post"]=relationship("Post",back_populates="comments")
    is_delete:Mapped[bool]=mapped_column(default=False,nullable=False)
