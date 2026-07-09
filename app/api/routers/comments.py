from fastapi import APIRouter, Depends, Path, Query
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, get_db
from app.models.user import User
from app.schemas.comment import CommentListResponse, CommentUpdate, ListCommentItem, CommentRead, CommentCreate
from app.services import comment_service


router = APIRouter()



@router.post('',response_model=CommentRead)
async def create(comment:CommentCreate,db:Session=Depends(get_db),current_user:User=Depends(get_current_user)):
    return comment_service.create_comment(comment,db,current_user)


@router.get("/{post_id}",response_model=list[ListCommentItem])
async def detail(post_id:int=Path(...,ge=1),db:Session=Depends(get_db),current_user:User=Depends(get_current_user)):
    return comment_service.detail(post_id,db,current_user)


@router.delete('/{comment_id}',status_code=204)
async def delete(comment_id:int=Path(...,ge=1),db:Session=Depends(get_db),current_user:User=Depends(get_current_user)):    
     comment_service.delete(comment_id,db,current_user)


@router.patch("/{comment_id}",response_model=CommentRead)
async def update(comment:CommentUpdate,comment_id:int=Path(...,ge=1),db:Session=Depends(get_db),current_user:User=Depends(get_current_user)):
    return comment_service.update(comment_id,comment,db,current_user)


@router.get("/{post_id}/list",response_model=CommentListResponse)
async def list_comments(post_id:int=Path(...,ge=1),page:int=Query(1,ge=1),page_size:int=Query(10,ge=1,le=100),db:Session=Depends(get_db),current_user:User=Depends(get_current_user)):
    return comment_service.list_comments(post_id,page,page_size,db,current_user)