# FastAPI Learn Demo

一个从 0 到 1 搭建的 FastAPI 后端学习项目。

# 首先创建 文档

    -mkdir app
    -touch app/__init__.py
    -touch app/main.py
    -touch requirements.txt
    -touch README.md

    ```
    fastapi_learn_demo/
    ├── app/
    │    ├── **init**.py
    │    └── main.py
    ├── requirements.txt
    └── README.md
    ```

# 第 2 步：写依赖

打开 requirements.txt，写：fastapi>=0.115,<1 uvicorn[standard]>=0.30,<1 解释：fastapi：写接口的框架 uvicorn：启动 FastAPI 的服务器
[standard]：安装 uvicorn 常用增强依赖

# 第 3 步：创建虚拟环境

在项目根目录执行：python3 -m venv .venv source .venv/bin/activate检查是否激活成功：which python

# 第 4 步：安装依赖 （拿到别的项目之后直接跳到 安装依赖）

```
python -m pip install -r requirements.txt
```

安装完检查：python -m pip list里面应该能看到：fastapi uvicorn

## 本地启动

```bash
python3 -m venv .venv
source .venv/bin/activate

# deactivate 退出虚拟环境
deactivate
python -m pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

# 第 5 步：写第一个 FastAPI 应用

打开 app/main.py，写：

```
from fastapi import FastAPI

app = FastAPI()

@app.get("/") def read_root(): return {"message": "FastAPI is running"}

@app.get("/health") def health_check(): return {"status": "ok"}

```

先理解这几行：from fastapi import FastAPI 从 fastapi 这个包里导入 FastAPI 类。app = FastAPI() 创建一个后端应用对象。@app.get("/") 定义一个 GET
/ 接口。def read_root(): 当有人访问 / 时，执行这个函数。return {"message": "FastAPI is running"} 返回 JSON 数据。

# 第 6 步：启动服务

在项目根目录执行： `uvicorn app.main:app --reload --host 127.0.0.1 --port 8000 `
这里重点理解：app.main:app 意思是：app/main.py 文件里的 app 变量打开浏览器访问： http://127.0.0.1:8000/ http://127.0.0.1:8000/health
http://127.0.0.1:8000/docs 你应该看到：{"message": "FastAPI is running"} 和：{"status": "ok"}

app.main：表示 app/main.py app.main:app：表示读取 main.py 里的 app 对象 --reload：代码改了自动重启，开发时用 --port 8000：服务端口

## 创建管理员

```bash
python scripts/create_admin.py

```

## docker 操作

```
    docker compose up -d

```

## 用户账号：

```admin admin123456 /user 123456

```

## Quick Start

1. Create virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
Install dependencies
pip install -r requirements.txt
Create env file
cp .env.example .env
Start PostgreSQL
docker compose up -d
Run migrations
alembic upgrade head
Start app
uvicorn app.main:app --reload
Open docs
http://127.0.0.1:8000/docs
```
