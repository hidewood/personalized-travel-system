# 后端代码运行
1. 配置环境
   - 安装 Python 3.10 及以上版本。
   - 使用命令 python -m venv venv 创建虚拟环境。
   - 激活虚拟环境：
     - Windows：venv\Scripts\activate
     - macOS/Linux：source venv/bin/activate
2. 安装依赖
   - 执行命令 pip install -r requirements.txt 安装项目依赖。(需要在虚拟环境下执行)
3. 配置数据库
   - 目前在flask中迁移数据库存在部分问题，新增字段之后无法进行迁移，但因为目前在测试阶段，所以直接删除原有数据库再重新生成即可。
   - mysql -u root -p -e "CREATE DATABASE travel_system CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
   - 后续阶段会解决这个问题。

4. 解决数据库迁移问题
   1. 首先确认模型中已经添加了新的字段
   2. 接着将数据库迁移状态标记为最新版本，以解决之前迁移可能存在的不一致问题:Set-Location backend; $env:FLASK_APP="app.py"; python -m flask db stamp head
   3. 然后生成新的迁移脚本，用于添加新字段：Set-Location backend; $env:FLASK_APP="app.py"; python -m flask db migrate -m "Add tags field to User model"
   4. 最后，我应用了迁移，将变更应用到数据库:Set-Location backend; $env:FLASK_APP="app.py"; python -m flask db upgrade

