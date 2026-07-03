# router.py是为了让所有的路由对象都可以被应用对象包含到应用中，使它们生效
#然后统一暴露api_router对象 给main.py使用
# 这样就可以在main.py中直接包含api_router对象，而不需要包含每个路由对象
from fastapi import APIRouter 

from app.api.routers.health import router as health_router
from app.api.routers.users import router as users_router
from app.api.routers.auth import router as auth_router

api_router = APIRouter()

api_router.include_router(health_router, tags=["health"])
api_router.include_router(users_router,tags=["users"]) 
api_router.include_router(auth_router,tags=["auth"])