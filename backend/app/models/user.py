# 导入刚刚在 database.py 里定义的 Base 基类
from app.database import Base

# 导入 SQLAlchemy 的映射工具
from sqlalchemy.orm import Mapped, mapped_column

# 导入 String 类型（对应 MySQL 的 VARCHAR）
from sqlalchemy import String


# 定义 User 类，继承 Base。这会自动拥有 id、create_time、update_time 这三个字段
class User(Base):
    # __tablename__ 固定写法，指定 MySQL 里的表名叫 users
    __tablename__ = "users"
    
    # __table_args__ 固定写法，用来放表的额外配置。这里加了表注释
    __table_args__ = {"comment": "用户信息表"}

    # 定义 username 字段：String(50) 表示最大长度 50，nullable=False 表示不能为空
    username: Mapped[str] = mapped_column(String(50), comment="账号", nullable=False)
    
    # 定义 password 字段
    password: Mapped[str] = mapped_column(String(255), comment="密码", nullable=False)
    
    # 定义 name 字段（真实姓名）
    name: Mapped[str] = mapped_column(String(50), comment="名称", nullable=False)
    
    # 定义 role 字段（角色），注释里写了说明
    role: Mapped[str] = mapped_column(String(50), comment="角色：student-学生，admin-管理员", nullable=False)
    
    # 定义 email 字段：Mapped[str | None] 表示这个字段允许为 null（None）
    email: Mapped[str | None] = mapped_column(String(50), comment="邮箱", nullable=True) # 这里原代码写了 nullable=False，如果允许为空应该改成 True，看你的业务需求
    
    # 定义 phone 字段
    phone: Mapped[str | None] = mapped_column(String(50), comment="手机号", nullable=True)
    
    # 定义 avatar 字段
    avatar: Mapped[str | None] = mapped_column(String(50), comment="头像", nullable=True)
    
    # 定义 status 字段：默认值是 1，表示正常状态
    status: Mapped[int] = mapped_column(default=1, comment="状态：1-正常，0-禁用")