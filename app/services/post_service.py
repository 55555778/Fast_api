import logging
from pathlib import Path
from typing import Optional
from uuid import uuid4

from fastapi import HTTPException, UploadFile,status
from sqlalchemy import or_
from sqlalchemy.orm import Session

from app.core.auth import ensure_owner_or_admin
from app.models.post import Post
from app.models.tag import Tag
from app.models.user import User
from app.schemas.post import PostCreate, PostListResponse, PostUpdate

logger = logging.getLogger(__name__)

UPLOAD_DIR= Path("uploads")
ALLOWED_CONTENT_TYPES={
    "text/plain", # 文本文件
}
MAX_FILE_SIZE = 1 * 1024 * 1024  # 1MB



def get_item(db:Session,post_id:int)->Post:
    post = db.query(Post).filter(Post.id==post_id,Post.is_delete.is_(False)).first()
    if not post :
        raise HTTPException(status_code=404,detail="Post not found")
    return post

def create(db:Session,post_in:PostCreate,current_user:User)->Post:
    post=Post(
            title=post_in.title,
            content=post_in.content,
            owner_id=current_user.id
    )

    db.add(post)
    db.commit()
    db.refresh(post)
    logger.info(
       "Post created: post_id=%s owner_id=%s",
        post.id,
        current_user.id,
    )
    return post
    



def list_posts(db:Session,current_user:User,page:int=1,page_size:int=10,search:Optional[str]=None)->PostListResponse:
    query= db.query(Post).filter(Post.is_delete.is_(False))# 过滤出未删除的帖子

    # 非管理员用户只能查看自己的帖子
    if current_user.role != "admin":
        query=query.filter(Post.owner_id==current_user.id)
    # 搜索标题或内容
    if search:
        search_like = f"%{search}%" # 模糊查询
        query=query.filter( # 过滤出标题或内容包含搜索关键词的帖子
            or_(
                Post.title.ilike(search_like),
                Post.content.ilike(search_like)
            )
        )
    total= query.count() # 统计符合条件的帖子数量

    # 分页查询
    posts = (query
             .order_by(Post.id.desc()) # 按 ID 降序排序
             .offset((page-1)*page_size) # 跳过 (page-1) 页的帖子数量
             .limit(page_size) # 每页返回 page_size 个帖子
             .all() # 执行查询，返回符合条件的帖子列表
             )
    return {
        "items":posts,
        "total":total,
        "page":page,
        "size":page_size
    }


def update(post_id:int,db:Session,update_in:PostUpdate,current_user:User)->Post:
    post = get_item(db,post_id)
    ensure_owner_or_admin(current_user,post.owner_id)

    
    if update_in.title is not None:
        post.title=update_in.title
    
    if update_in.content is not None:
        post.content=update_in.content
    db.add(post)
    db.commit()
    db.refresh(post)
    return post



def delete(db:Session,id:int,current_user:User)->None:
        post = get_item(db,id)
        ensure_owner_or_admin(current_user,post.owner_id)


       
        post.is_delete=True

        db.commit()
        logger.info(
            "Post deleted: post_id=%s operator_id=%s",
            post.id,
            current_user.id,
        )


def detail(post_id:int,db:Session,current_user:User)->Post:

    post = get_item(db,post_id)

    ensure_owner_or_admin(current_user,post.owner_id)

    return post




async def upload(file:UploadFile,db:Session,current_user:User)->Post:
   
    # 检查文件类型
    if file.content_type not in ALLOWED_CONTENT_TYPES:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="File type not allowed")
    # 读取文件内容


    content = await file.read() # 读取文件内容
 # 检查文件大小
    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="File size exceeds limit")
  
    
   
    # 提取文件名称，去掉后缀
    fullname = Path(file.filename or "").stem
    # 提取文件后缀
    suffix = Path(file.filename or "").suffix
    # 生成安全的文件名
    safe_filename = f"{uuid4().hex}{suffix}"
    # 构建文件路径
    file_path = UPLOAD_DIR / safe_filename
    # 保存文件
    UPLOAD_DIR.mkdir(exist_ok=True)

    # 写入文件内容
    with file_path.open("wb") as buffer:
        buffer.write(content)

    # 创建帖子
    post =Post(
        title=fullname,
        content=content.decode("utf-8"), # 解码文件内容为字符串
        owner_id=current_user.id
    )
    db.add(post)
    db.commit()
    db.refresh(post)
    logger.info(
    "Post uploaded from file: post_id=%s filename=%s owner_id=%s",
    post.id,
    file.filename,
    current_user.id,
)
    return post 



def bind_tags(post_id:int,tag_id:int,db:Session,current_user:User)->Post:
    post=db.query(Post).filter(Post.id==post_id,Post.is_delete.is_(False)).first()
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Post not found")

    ensure_owner_or_admin(current_user,post.owner_id)

    tag = db.query(Tag).filter(Tag.id==tag_id,Tag.is_delete.is_(False)).first()
    if not tag:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Tag not found")
    

    if tag not in post.tags:
          post.tags.append(tag)
    db.add(post)
    db.commit()
    db.refresh(post)
    logger.info("Post bound: post_id=%s tag_id=%s",post.id,tag.id)
    return post



def unbind_tags(post_id:int,tag_id:int,db:Session,current_user:User)->Post:
    post=db.query(Post).filter(Post.id==post_id,Post.is_delete.is_(False)).first()
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Post not found")

    ensure_owner_or_admin(current_user,post.owner_id)

    tag = db.query(Tag).filter(Tag.id==tag_id,Tag.is_delete.is_(False)).first()
    if not tag:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Tag not found")
    

    if tag in post.tags:
          post.tags.remove(tag)
    else:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="Tag not bound to post")


    db.add(post)
    db.commit()
    db.refresh(post)
    logger.info("Post unbound: post_id=%s tag_id=%s",post.id,tag.id)
    return post