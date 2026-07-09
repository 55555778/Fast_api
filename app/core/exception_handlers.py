from fastapi import Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException
import logging

logger = logging.getLogger(__name__)
# 自定义HTTP异常处理函数
async def http_exception_handler(request: Request, exc: StarletteHTTPException):
    logger.warning(
        "HTTP exception: status_code=%s path=%s detail=%s",
        exc.status_code,
        request.url.path,
        exc.detail,
)
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "code": exc.status_code,
            "message": exc.detail,
            "data": None,
        },
        headers=getattr(exc, "headers", None),
        
    )

# 自定义请求验证异常处理函数
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    logger.warning(
        "Validation error: path=%s errors=%s",
        request.url.path,
        exc.errors(),
)
    errors = []

    for error in exc.errors():
        loc = ".".join(str(item) for item in error.get("loc", []))
        errors.append({
            "field": loc,
            "message": error.get("msg"),
        })

    return JSONResponse(
        status_code=422,
        content={
            "code": 422,
            "message": "Validation error",
            "data": errors,
        },
    )