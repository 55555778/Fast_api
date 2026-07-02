
from fastapi import FastAPI # 导入 FastAPI 类，用于创建应用对象
from app.api.router import api_router # 导入路由对象
from app.core.config import settings # 导入应用配置实例

# 注册路由
# 注册中间件
# 注册异常处理
# 启动配置

app = FastAPI(
    title=settings.app_name,
    debug=settings.debug
) # 创建一个 FastAPI 实例，用于定义应用
# 这是创建 FastAPI 应用对象。

app.include_router(api_router,prefix=settings.api_v1_prefix) # 注册路由对象，将路由对象包含到应用中

@app.get("/")
async def read_root():
    return {
            "message": "FastAPI is running successfully!",
            "app_name": settings.app_name,
            "environment": settings.app_env,
        }
