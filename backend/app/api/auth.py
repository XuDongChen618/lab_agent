# APIRouter：用来创建路由分组的类（把相关的接口写在一起）
# Depends：FastAPI 的依赖注入工具，用来在路由函数里自动调用其他函数（比如获取数据库连接）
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

# 创建路由实例
# prefix="/api/v1/auth"：这个分组下所有接口都会自动加上这个前缀
# tags=["权限验证"]：在 Swagger 文档里，这个分组的名字叫“权限验证”
router = APIRouter(prefix="/auth", tags=["权限验证"])

# 定义一个 POST 请求，路径是 /login（加上前缀就是 /api/v1/auth/login）
@router.post("/login")
# def login(...)：路由函数。
# data: LoginRequest：告诉 FastAPI 把请求体（JSON）按 LoginRequest 的格式解析
# db: Session = Depends(get_db)：依赖注入，FastAPI 会自动调用 get_db，把生成的 db 传进来
def login(data: LoginRequest, db: Session = Depends(get_db)):
    # db.query(User)：相当于 SELECT * FROM users
    # .filter(User.username == data.username)：加上 WHERE username = 'xxx'
    # .first()：取查询结果的第一条记录。如果没有查到，返回 None
    user = db.query(User).filter(User.username == data.username).first()

    # 判断账号是否存在
    if not user:
        return {"code": 400, "message": "账号不存在"}
        
    # 判断密码是否匹配（这里现在是明文比对，建议后续加密）
    if not verify_password(data.password, user.password):
        return {"code": 400, "message": "账号或密码错误"}

    if user.status == 0:
        return {"code": 403, "message": "账号已被禁用，请联系管理员"}

    token  = create_access_token(user.id)  # 生成 JWT token，这里传入的是用户的 id

    # 如果都正确，返回成功结果
    return {
        "code": 200,
        "message": "登录成功",
        # UserResponse.model_validate(user)：把查出来的 SQLAlchemy 对象转换成 Pydantic 对象，自动过滤掉 password 字段
        "data": {
            "token": token,
            "user": UserResponse.model_validate(user)   
        }
    }