


import logging

from fastapi import HTTPException,status
from sqlalchemy.orm import Session

from app.core.auth import ensure_admin
from app.models.post import Post
from app.models.tag import Tag
from app.models.user import User
from app.schemas.post import PostListResponse
from app.schemas.tag import TagListItem, TagRead

logger = logging.getLogger(__name__)
def create(name:str,db:Session,user:User)->Tag:
    ensure_admin(user)
    tag =db.query(Tag).filter(Tag.name==name,Tag.is_delete.is_(False)).first()
    if tag is not None:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="Tag already exists")
    new_tag = Tag(name=name)
    db.add(new_tag)
    db.commit()
    db.refresh(new_tag)
    logger.info(
    "Tag created: tag_id=%s name=%s operator_id=%s",
    new_tag.id,
    new_tag.name,
    user.id,
)
    return new_tag
    


def delete (tag_id:int,db:Session,user:User)->None:
    ensure_admin(user) 
    tag = db.query(Tag).filter(Tag.id==tag_id,Tag.is_delete.is_(False)).first()
    if tag is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Tag not found")
    tag.is_delete=True
    db.commit()
    logger.info(
    "Tag deleted: tag_id=%s operator_id=%s",
    tag.id,
    user.id,
)


def update(tag_id:int,name:str,db:Session,user:User)->TagRead:
    ensure_admin(user)

    exists = db.query(Tag).filter(
    Tag.name == name,
    Tag.id != tag_id,
    Tag.is_delete.is_(False)
    ).first()

    if exists:
        raise HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail="Tag already exists"
    )

    
    tag = db.query(Tag).filter(Tag.id==tag_id,Tag.is_delete.is_(False)).first()
    if tag is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Tag not found")
    tag.name=name
    db.add(tag)
    db.commit()
    db.refresh(tag)
    logger.info(
    "Tag updated: tag_id=%s name=%s operator_id=%s",
    tag.id,
    tag.name,
    user.id,
)
    return tag



def list_tags(page:int,size:int,db:Session)->TagListItem:
    query = db.query(Tag).filter(Tag.is_delete.is_(False))

    total = query.count()
    # offset 是从0开始的，所以需要减1
    items =( query.offset((page-1)*size).limit(size).all())
    return {"total":total,"items":items,"page":page,"size":size}




def list_posts_by_tag(tag_id:int,page:int,size:int,db:Session)->PostListResponse:
    tag = db.query(Tag).filter(Tag.id==tag_id,Tag.is_delete.is_(False)).first()

    if tag is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Tag not found")
    

    # join 是用来跨表查询的；join(Post.tags) 是利用 relationship 自动连接 posts、post_tags、tags，从而查出某个标签下的文章。
    query = (
    db.query(Post)
    .join(Post.tags)
    .filter(
        Tag.id == tag_id,
        Post.is_delete.is_(False)
    )
    )
    total = query.count()

    items =( query.order_by(Post.id.desc()).offset((page-1)*size).limit(size).all())

    
    return {"total":total,"items":items,"page":page,"size":size}


