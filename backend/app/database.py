# 从 sqlalchemy.orm 导入：
# sessionmaker：用来创建数据库会话工厂的函数（相当于生产“数据库连接”的流水线）
# DeclarativeBase：SQLAlchemy 2.0 中用来定义数据库模型基类的类
# Mapped：类型注解，告诉 SQLAlchemy 这个字段映射的是什么类型
# mapped_column：定义数据库列的配置（比如主键、注释、默认值等）
from sqlalchemy.orm import sessionmaker, DeclarativeBase, Mapped, mapped_column

# create_engine：创建数据库引擎（核心，负责管理连接池）
# DateTime：SQLAlchemy 里的时间类型，对应 MySQL 的 DATETIME
from sqlalchemy import create_engine, DateTime

# 导入我们刚才写的配置对象，拿到数据库连接字符串
from app.config import settings

# datetime：Python 内置的时间模块，用来生成当前时间
from datetime import datetime


# 创建数据库引擎。传入数据库连接字符串（比如 mysql+pymysql://root:...）
# 引擎会自动管理连接池，不用我们每次手动去连
engine = create_engine(settings.DATABASE_URL)

# 创建数据库会话工厂。
# bind=engine：绑定上面创建的引擎
# autoflush=False：关闭自动刷新（防止在查询时自动把未提交的数据刷进数据库，避免一些诡异 Bug）
SessionLocal = sessionmaker(bind=engine, autoflush=False)

# 定义一个获取数据库会话的函数。这是 FastAPI 的依赖注入函数
def get_db():
    # 每次调用 get_db，都会创建一个新的数据库会话
    db = SessionLocal()
    try:
        # yield 是生成器的语法。把 db 交给路由函数使用
        # 路由函数执行完（或者抛出异常）后，会回到这里继续执行下面的 finally
        yield db
    finally:
        # 无论成功还是失败，最终都会关闭 db 连接，把连接还给连接池，防止连接泄漏
        db.close()


# 定义一个基类，所有的数据库模型（比如 User）都要继承它
class Base(DeclarativeBase):
    # 定义 id 字段：类型是整数，primary_key=True 表示主键，autoincrement=True 表示自动递增
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True, comment="主键id")
    
    # 定义 create_time 字段：类型是 DateTime，默认值是当前时间（default=datetime.now）
    create_time: Mapped[datetime] = mapped_column(DateTime, comment="创建时间", default=datetime.now)
    
    # 定义 update_time 字段：默认值是当前时间，并且每次更新记录时会自动更新（onupdate=datetime.now）
    update_time: Mapped[datetime] = mapped_column(DateTime, comment="更新时间", default=datetime.now, onupdate=datetime.now)