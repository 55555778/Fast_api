from fastapi import Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException


# 自定义HTTP异常处理函数
async def http_exception_handler(request: Request, exc: StarletteHTTPException):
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