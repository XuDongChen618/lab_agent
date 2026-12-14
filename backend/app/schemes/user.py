# 从 pydantic 导入 BaseModel（所有数据校验模型的基类）
from pydantic import BaseModel

# 导入 ConfigDict（用来配置 Pydantic 模型的行为）
from pydantic import ConfigDict


# 定义 UserResponse，用于返回给前端的数据格式
class UserResponse(BaseModel):
    # 声明前端能看到的字段和类型
    id: int
    username: str
    name: str
    role: str
    email: str | None = None  # 默认值为 None
    phone: str | None = None
    status: int

    # 这个配置极其重要。from_attributes=True 允许把 SQLAlchemy 的 User 对象直接丢进来，
    # Pydantic 会自动去对象里找对应的属性（比如 user.username），而不是去找字典的键
    model_config = ConfigDict(from_attributes=True)