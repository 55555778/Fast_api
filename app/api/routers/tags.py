


from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, get_db
from app.schemas.post import PostListResponse
from app.schemas.tag import TagCreate, TagListItem, TagRead
from app.services import tag_service


router = APIRouter()



@router.post('',response_model=TagRead)
async def create(create_data:TagCreate,db:Session=Depends(get_db),current_user=Depends(get_current_user)):
    return tag_service.create(create_data.name,db,current_user)


@router.delete('/{tag_id}',status_code=204)
async def delete(tag_id:int,db:Session=Depends(get_db),current_user=Depends(get_current_user)):
    tag_service.delete(tag_id,db,current_user)


@router.patch("/{tag_id}",response_model=TagRead)
async def update(tag_id:int,update_data:TagCreate,db:Session=Depends(get_db),current_user=Depends(get_current_user)):
    return tag_service.update(tag_id,update_data.name,db,current_user)


@router.get("",response_model=TagListItem)
async def get_list (page:int=Query(1,ge=1),page_size:int=Query(10,ge=1,le=100)  , db:Session=Depends(get_db)):
    return tag_service.list_item(page,page_size,db)


@router.get('/{tag_id}/posts',response_model=PostListResponse)
async def get_post(tag_id:int,page:int=Query(1,ge=1),page_size:int=Query(1,ge=1,le=100),db:Session=Depends(get_db),current_user =Depends(get_current_user)):
    return tag_service.get_post(tag_id,page,page_size,db)
