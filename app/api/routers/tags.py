



from fastapi import APIRouter, Depends, Query,Path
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
async def delete(tag_id:int=Path(...,ge=1),db:Session=Depends(get_db),current_user=Depends(get_current_user)):
    tag_service.delete(tag_id,db,current_user)


@router.patch("/{tag_id}",response_model=TagRead)
async def update(update_data:TagCreate,tag_id:int=Path(...,ge=1),db:Session=Depends(get_db),current_user=Depends(get_current_user)):
    return tag_service.update(tag_id,update_data.name,db,current_user)


@router.get("",response_model=TagListItem)
async def get_list (page:int=Query(1,ge=1),page_size:int=Query(10,ge=1,le=100)  , db:Session=Depends(get_db)):
    return tag_service.list_tags(page,page_size,db)


@router.get('/{tag_id}/posts',response_model=PostListResponse)
async def list_posts_by_tag(tag_id:int=Path(...,ge=1),page:int=Query(1,ge=1),page_size:int=Query(10,ge=1,le=100),db:Session=Depends(get_db),current_user =Depends(get_current_user)):
    return tag_service.list_posts_by_tag(tag_id,page,page_size,db)
