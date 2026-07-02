from fastapi import APIRouter # 导入 APIRouter 类，用于创建路由

router = APIRouter() # 创建一个 APIRouter 实例，用于定义路由,一组接口的集合

@router.get("/health")
async def health_check():
    return {"message": "ok"} # 返回健康检查的状态信息