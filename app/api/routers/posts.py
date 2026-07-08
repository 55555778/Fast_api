from typing import Optional

from fastapi import APIRouter, Depends, File, UploadFile
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, get_db
from app.schemas.post import PostCreate, PostListResponse, PostRead, PostUpdate
from app.services import post_service

router = APIRouter()





@router.post('/upload',response_model=PostRead)
async def upload_file( 
    file:UploadFile = File(...),
    db=Depends(get_db),
    current_user=Depends(get_current_user)):
    return await post_service.upload(file,db,current_user)



@router.post('/{post_id}/tags/{tag_id}',response_model=PostRead)
async def bind_tag(post_id:int,tag_id:int,db:Session=Depends(get_db),current_user =Depends(get_current_user)):
    return post_service.bind_tags(post_id,tag_id,db,current_user)

@router.delete('/{post_id}/tags/{tag_id}',response_model=PostRead)
async def unbind_tag(post_id:int,tag_id:int,db:Session=Depends(get_db),current_user =Depends(get_current_user)):
    return post_service.unbind_tags(post_id,tag_id,db,current_user)

@router.post('',response_model=PostRead)
async def create_post(post_in:PostCreate,db:Session=Depends(get_db),current_user =Depends(get_current_user)):
    return post_service.create(db,post_in,current_user)



@router.get('',response_model=PostListResponse)
async def list_posts(db:Session=Depends(get_db),current_user =Depends(get_current_user),page:int=1,page_size:int=10,search:Optional[str]=None):
    return post_service.list_posts(db,current_user,page,page_size,search)


@router.patch('/{post_id}',response_model=PostRead)
async def update_post(post_id:int,update_in:PostUpdate,db:Session=Depends(get_db),current_user =Depends(get_current_user)):
    return post_service.update(post_id,db,update_in,current_user)


@router.delete('/{post_id}',status_code=204)
async def delete_post(post_id:int,db:Session=Depends(get_db),current_user =Depends(get_current_user)):
    post_service.delete(db,post_id,current_user)
 

@router.get('/{post_id}',response_model=PostRead)
async def get_detail(post_id:int,db:Session=Depends(get_db),current_user= Depends(get_current_user)):
    return post_service.detail(post_id,db,current_user)




