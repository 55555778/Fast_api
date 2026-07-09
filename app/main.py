
import logging

from app.api.router import api_router # 导入路由对象
from app.core.config import settings # 导入应用配置实例
from pathlib import Path # 导入 Path 类，用于处理文件路径
from fastapi.staticfiles import StaticFiles # 导入静态文件处理类
from fastapi.exceptions import RequestValidationError # 导入请求验证异常类
# 注册自定义异常处理函数
from app.core.exception_handlers import (
    http_exception_handler,
    validation_exception_handler,
)


from fastapi import FastAPI, HTTPException as FastAPIHTTPException
from starlette.exceptions import HTTPException as StarletteHTTPException
# 配置日志
from app.core.logging import setup_logging
# 注册日志中间件
from app.middleware.logging import RequestLoggingMiddleware

# 注册路由
# 注册中间件
# 注册异常处理
# 启动配置
# 配置日志
setup_logging(settings.log_level)

logger = logging.getLogger(__name__)
app = FastAPI(
    title=settings.app_name,
    debug=settings.debug
) # 创建一个 FastAPI 实例，用于定义应用

app.add_middleware(RequestLoggingMiddleware) # 注册日志中间件
# 这是创建 FastAPI 应用对象。
app.add_exception_handler(FastAPIHTTPException, http_exception_handler)
app.add_exception_handler(StarletteHTTPException, http_exception_handler)
app.add_exception_handler(RequestValidationError, validation_exception_handler)
# 记录日志
logger.info("FastAPI application started")
logger.info("App name: %s", settings.app_name)
logger.info("Environment: %s", settings.app_env)
logger.info("Log level: %s", settings.log_level)
# 注册静态文件处理
UPLOAD_DIR=Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)
app.mount("/uploads",StaticFiles(directory=UPLOAD_DIR),name="uploads")


app.include_router(api_router,prefix=settings.api_v1_prefix) # 注册路由对象，将路由对象包含到应用中

@app.get("/")
async def read_root():
    return {
            "message": "FastAPI is running successfully!",
            "app_name": settings.app_name,
            "environment": settings.app_env,
        }
