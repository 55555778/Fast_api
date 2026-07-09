

from fastapi import HTTPException,status
from sqlalchemy.orm import Session

from app.core.auth import ensure_owner_or_admin
from app.models.post import Post
from app.models.user import User
from app.schemas.comment import CommentCreate, CommentListResponse, CommentUpdate
from app.models.comment import Comment
from app.schemas.post import PostListResponse

def create_comment(comment:CommentCreate,db:Session,current_user:User)->Comment:
    post = db.query(Post).filter(Post.id==comment.post_id,Post.is_delete.is_(False)).first()
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Post not found")

    new=Comment(
        content=comment.content,
        post_id=comment.post_id,
        owner_id=current_user.id,
    )

    db.add(new)
    db.commit()
    db.refresh(new)
    return new


def detail(post_id:int,db:Session,current_user:User)->list[Comment]:
    # 检查post 是否存在
    post = db.query(Post).filter(Post.id==post_id,Post.is_delete.is_(False)).first()
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Post not found")

    # 按照时间降序
    comments = db.query(Comment).filter(Comment.post_id==post_id,Comment.is_delete.is_(False)).order_by(Comment.created_at.desc()).all() 
    return comments



def delete(comment_id:int,db:Session,current_user:User)->None:
    comment = db.query(Comment).filter(Comment.id==comment_id,Comment.is_delete.is_(False)).first()
    if not comment:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Comment not found")
    ensure_owner_or_admin(current_user,comment.owner_id)

    comment.is_delete=True
   
    db.commit()
    db.refresh(comment)


def update(comment_id:int,comment:CommentUpdate,db:Session,current_user:User)->Comment:
    _comment = db.query(Comment).filter(Comment.id==comment_id,Comment.is_delete.is_(False)).first()
    if not _comment:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Comment not found")
    ensure_owner_or_admin(current_user,_comment.owner_id)
    
    if comment.content is not None:
         _comment.content=comment.content

    db.commit()
    db.refresh(_comment)
    return _comment


def list_comments(post_id:int,page:int,page_size:int,db:Session,current_user:User)->CommentListResponse:
    # 检查post 是否存在
    post = db.query(Post).filter(Post.id==post_id,Post.is_delete.is_(False)).first()
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Post not found")
    # 分页查询
    query = db.query(Comment).filter(
        Comment.post_id == post_id,
        Comment.is_delete.is_(False)
    )

    total = query.count()

    comments = (
        query
        .order_by(Comment.created_at.desc())
        .offset((page - 1) * page_size)
        .limit(page_size)
        .all()
    )

    return {
        "items":comments,
        "total":total,
        "page":page,
        "size":page_size,
    }


