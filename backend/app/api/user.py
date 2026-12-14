from fastapi import APIRouter, Depends

# 导入我们刚才定义的登录请求模型
from app.schemes.auth import LoginRequest

# 导入 SQLAlchemy 的 Session 类，用来做类型注解
from sqlalchemy.orm import Session

# 导入获取数据库连接的函数
from app.database import get_db

# 导入数据库的 User 模型，用来查表
from app.models.user import User

# 导入响应模型，用来格式化返回数据
from app.schemes.user import UserResponse

from app.utils.password import verify_password

from app.utils.jwt import create_access_token

from app.dependencies.auth import get_current_user

router = APIRouter(prefix="/user", tags=["用户信息接口"])

@router.get("/info")
def get_user_info(current_user: User = Depends(get_current_user)):
    """获取当前用户信息"""
    return {
        "code": 200,
        "message": "请求成功",
        "data": UserResponse.model_validate(current_user)
    }