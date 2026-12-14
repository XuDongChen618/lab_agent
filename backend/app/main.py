# 导入 FastAPI 核心类，用来创建应用
from fastapi import FastAPI

# 导入 User 模型。这一步非常关键！
# 虽然这里看起来没用到 User，但只有导入了它，它才会被注册到 Base 的 metadata 里，
# 下面执行 create_all 时，才能知道有 users 这张表要创建
from app.models.user import User

# 导入数据库引擎和基类
from app.database import engine, Base

# 导入 auth.py 里的路由实例，并起个别名避免冲突
from app.api.auth import router as auth_router

from app.api import api

from starlette.middleware.cors import CORSMiddleware

from fastapi import HTTPException
from fastapi.exceptions import RequestValidationError
from app.common.exceptions import (
    BusinessException,
    bussiness_excpetion_hadler,
    http_excpetion_hadler,
    validation_excpetion_hadler,
    global_excpetion_hadler,
)

# 核心：让 SQLAlchemy 根据 Base 下所有继承的模型，自动去数据库里创建表
# 如果表已经存在，会自动跳过，不会报错
Base.metadata.create_all(bind=engine)

# 创建 FastAPI 应用实例
app = FastAPI()
app.include_router(api)  # 把 api.py 里的路由注册到 app 上

# 把 auth_router 里的所有接口（比如 /login）注册到 app 上
app.include_router(auth_router)

# 注册异常处理器
app.add_exception_handler(BusinessException, bussiness_excpetion_hadler)
app.add_exception_handler(HTTPException, http_excpetion_hadler)
app.add_exception_handler(RequestValidationError, validation_excpetion_hadler)
# 全局的异常兜底，必须放在最后注册！！
app.add_exception_handler(Exception, global_excpetion_hadler)

origins = [
	"http://localhost:5173",
	"http://127.0.0.1:5173",
]

app.add_middleware(
	CORSMiddleware,
	allow_origins=origins,        # 允许的前端源，不要直接写 ["*"]
	allow_credentials=True,       # ✅ 关键：允许前端携带 Authorization token
	allow_methods=["*"],          # 允许所有请求方法 GET POST PUT DELETE OPTIONS
	allow_headers=["*"],          # 允许所有请求头（包含Authorization）
)

# 定义一个根路径的 GET 接口，用来测试服务是否正常
@app.get("/")
def root():
    return {"message": "Hello FastAPI"}