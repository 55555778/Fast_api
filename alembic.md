好，进入 Alembic：数据库迁移管理。之前我们用过：Base.metadata.create_all(bind=engine) 它适合学习，但不适合正式项目。原因是：create_all 只会创建不存在的表不会可靠地管理字段修改、索引修改、回滚 Alembic 解决的是：数据库结构变更要有版本记录比如：第 1 版：创建 users 表第 2 版：给 users 加 avatar_url 字段第 3 版：给 email 加唯一索引第 1 步：安装 Alembic
requirements.txt 加：alembic>=1.13,<2 安装：python -m pip install -r requirements.txt 第 2 步：初始化 Alembic 在项目根目录执行：alembic init
alembic 会生成：alembic/ ├── env.py ├── README ├── script.py.mako └── versions/ alembic.ini 第 3 步：修改 alembic.ini 找到：sqlalchemy.url =
driver://user:pass@localhost/dbname 先改成：sqlalchemy.url =
postgresql+psycopg://postgres:postgres@127.0.0.1:5432/fastapi_learn_demo 后面我们再改成从 .env 读取。第 4 步：修改 alembic/env.py 找到：target_metadata
= None 改成：from app.db.session import Base from app.models.user import User

target_metadata = Base.metadata 解释：Base.metadata 里面记录了所有 SQLAlchemy 模型的表结构。from app.models.user import
User 这行的作用不是直接使用 User，而是让 Python 加载这个模型。只有模型被导入，Base.metadata 才知道有 users 表。第 5 步：注意当前数据库已经有 users 表你现在之前已经用 create_all() 建过 users 表。如果你直接执行：alembic
revision --autogenerate -m "create users table"
Alembic 会对比：模型结构 vs 当前数据库结构因为表已经存在，它可能生成空迁移，或者只生成差异。学习阶段有两个选择：方案 A：保留当前数据库，把 Alembic 标记为当前版本适合不想清数据。方案 B：重置数据库，用 Alembic 从零创建表适合学习数据库迁移完整流程。我建议你现在用 方案 B，因为你是在学从 0 到 1。第 6 步：重置数据库注意：这会清空当前 Docker
PostgreSQL 数据。docker compose down -v docker compose up -d 等数据库启动后，先不要用 create_all()。第 7 步：生成迁移文件 alembic revision
--autogenerate -m "create users table" 生成文件在：alembic/versions/xxxx_create_users_table.py 打开它，你应该能看到类似：op.create_table( "users", ...
) 第 8 步：执行迁移 alembic upgrade head 然后检查表：docker compose exec postgres psql -U postgres -d fastapi_learn_demo -c
"\dt" 应该看到：alembic_version users alembic_version 是 Alembic 用来记录当前数据库版本的表。你现在要理解的核心 models/user.py 是 Python 里定义表结构

alembic revision --autogenerate根据模型和数据库差异生成迁移脚本

alembic upgrade head 真正把迁移应用到数据库以后流程就是：改模型生成迁移检查迁移文件执行迁移提交迁移文件到 Git 你完成到 alembic upgrade
head 后，把生成的迁移文件内容发我，我帮你检查是否正确。

### 常用的更新命令

```
    alembic revision --autogenerate -m "create users table"
    alembic upgrade head
```
