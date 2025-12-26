from fastapi import FastAPI
from pydantic import BaseModel
from typing_extensions import Annotated

app = FastAPI()

# 服务器在定义URL的时候，用了什么method，那么客户端在请求这个URL的时候就要使用相同的method
# GET:从服务器上获取资源
# POST：数据到服务器
# DELETE: 要删除服务器上的数据
# PUT：要求改服务器上的数据

# async
@app.get("/")
async def root():
    # 异步函数，协程
    # await 访问数据库() 等IO操作

    return {"message": "Hello World"}

# /hello/yjy
# /hello/yangjiayu
@app.get("/hello/{name}")
async def say_hello(name: str):
    return {"message": f"Hello {name}"}

from pydantic import Field

class LoginIn(BaseModel):
    # Field 的第一个参数： ... 代表该参数不能被省略
    email: Annotated[str,Field(...,description="邮箱")]
    password: Annotated[str,Field(...,min_length=6,max_length=20,description="密码")]

@app.post("/login")
async def login(login: LoginIn):
    return {"email": login.email, "password": login.password}

# formdata = {
#   "email": "yjy@qq.com",
#   "password": "111111"
# }
# data = LoginIn(**formdata)
# # 解包
# # 等价于：data = LoginIn(email=formdata['email'],password=['password'])

