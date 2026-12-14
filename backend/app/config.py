from pydantic_settings import BaseSettings, SettingsConfigDict
"""
从 pydantic_settings 库导入 BaseSettings 和 SettingsConfigDict
BaseSettings：专门用来做配置管理的基类，它支持从环境变量或 .env 文件读取数据
SettingsConfigDict：用来配置这个类怎么去读取环境变量（比如指定文件路径）
"""
from pathlib import Path
"""
Path：Python 内置库，用来处理文件路径，比直接拼字符串更规范
"""


BASE_DIR = Path(__file__).resolve().parent.parent #后端项目的根路径
"""
__file__：当前文件（config.py）的绝对路径
.resolve()：把路径解析成绝对路径（消除相对路径符号）
.parent：获取上一级目录（即 app 文件夹）
.parent：再获取上一级目录（即 backend 文件夹，因为 config.py 在 app 下）
最终 BASE_DIR 就是 backend 的根目录
"""

# 定义一个配置类，继承自 BaseSettings
class Settings(BaseSettings):
    # 声明一个叫 DATABASE_URL 的变量，类型是字符串
    # 这里的变量名必须和 .env 文件里的键名一模一样（全大写）
    DATABASE_URL: str
    JWT_SECRET_KEY: str
    JWT_EXPIRE_HOURS: int = 24
    JWT_ALGORITHM: str = "HS256"  # 给 JWT_ALGORITHM 设置默认值为 "HS256"，如果 .env 文件里没有这个键，就会用这个默认值

    # model_config 是 Pydantic 的固定配置项
    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",  # 告诉它去哪个文件读取环境变量（backend/.env）
        env_file_encoding="utf-8"    # 指定文件的编码格式，防止中文乱码
    )

# 实例化配置类。此时 Python 会自动去读 .env 文件，把里面的值赋给 settings 对象的属性
settings = Settings()