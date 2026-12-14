# 同样导入 Pydantic 的基类
from pydantic import BaseModel

from app.schemes.user import UserResponse


# 定义登录请求的数据格式
class LoginRequest(BaseModel):
    # 前端必须传 username 和 password，且必须是字符串
    username: str
    password: str

class LoginResponse(BaseModel):
  token: str
  user: UserResponse