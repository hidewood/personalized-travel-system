# 鸿雁智游 · 个性化旅游系统

从景点推荐到多目的地路线规划，再到旅行日记，鸿雁智游把一次出行分成三个环节。网页端和微信小程序共用 Flask 接口，业务数据存放在 MySQL。

[架构与功能](文档/个性化旅游系统架构与功能分析报告.md) · [本地运行](#本地运行) · [算法说明](文档/个性化旅游系统后端算法详解.md) · [项目报告](报告/)

## 从功能读源码

| 场景 | 可以做什么 | 从这里读 |
| --- | --- | --- |
| 出发前 | 按兴趣查找地点，查看协同过滤推荐 | [景点接口](backend/routes/location.py) · [推荐接口](backend/routes/advanced_recommend.py) · [推荐说明](文档/协同过滤推荐系统功能说明.md) |
| 游览中 | 在多个目的地之间安排路线，比较距离、时间和通行方式 | [路径接口](backend/routes/path.py) · [出行策略](文档/智能出行策略实现总结.md) |
| 旅行后 | 创建、检索、分享和评价游记 | [游记接口](backend/routes/article.py) · [评论接口](backend/routes/article_comment.py) |

## 本地运行

以下按 Windows PowerShell 编写。网页联调需要两个终端，都从仓库根目录开始。根目录的 [package.json](package.json) 管理小程序代理，网页客户端有自己的依赖和启动命令。

### 1. 准备 MySQL

使用独立的本地开发数据库。[SQL 文件](backend/database/study_tour_system.sql) 会选择 `study_tour_system`，并包含 `DROP TABLE IF EXISTS`。导入前检查目标实例、库名和现有数据，避免在已有业务库上执行。

在隔离的 MySQL 实例中，从仓库根目录打开 MySQL 客户端，确认账号有建库和建表权限后，在客户端执行以下语句。

```sql
SOURCE backend/database/study_tour_system.sql
```

在 `backend/.env` 中配置自己的连接地址和应用密钥。下面的值仅用于说明格式，使用前替换为本地配置。详见 [配置入口](backend/config/__init__.py) 和 [后端忽略规则](backend/.gitignore)。

```dotenv
DATABASE_URL=mysql+pymysql://USER:PASSWORD@127.0.0.1:3306/study_tour_system?charset=utf8mb4
SECRET_KEY=REPLACE_WITH_A_LOCAL_SECRET
```

### 2. 启动 Flask 接口

准备 Python 3.10 或 3.11。第一组命令在 `backend` 下创建独立环境，后续启动只需重新进入该目录并执行最后一行。

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m flask --app app:create_app run --host 127.0.0.1 --port 5000
```

[应用工厂](backend/app.py) 启动时会连接数据库并检查数据表。若初始化失败，先核对 `DATABASE_URL` 指向的库、账号授权和 [Python 依赖](backend/requirements.txt)。

### 3. 启动 Vue 网页端

在第二个终端执行以下命令。

```powershell
cd frontend_logged/travel_system_logged
npm ci
npm run serve
```

打开 <http://localhost:8080/>。[Vue 开发配置](frontend_logged/travel_system_logged/vue.config.js) 将 `/api` 转到本机 5000 端口。先查看景点列表，再选择目的地测试路线。页面能打开但列表为空时，分别检查接口响应和数据库中的景点记录。

### 4. 按需调试微信小程序

用微信开发者工具导入 [Wechat_miniP](Wechat_miniP/)，先核对[小程序配置](Wechat_miniP/project.config.json)和[路线页面说明](Wechat_miniP/miniprogram/pages/route-plan/README.md)。

需要代理时，先把 [proxy-server.js](proxy-server.js) 中的目标地址改为当前开发环境的后端，再在仓库根目录运行 `npm install` 和 `npm start`。代理监听 3000 端口。真机调试还要确认手机能够访问所配置的服务地址。

## 进一步开发

- [网页客户端脚本](frontend_logged/travel_system_logged/package.json) 提供 `npm run lint` 和 `npm run build`。
- [后端说明](backend/README.md) 和 [前后端交互说明](文档/前后端交互功能.md) 列出更多接口与模块。导入数据时以实际 SQL 中的库名为准。
- [内容生成部署指南](文档/AIGC增强功能部署指南.md) 介绍可选的生成服务。外部服务需要各自的配置，个人密钥只放在本地。

---

[返回项目目录](https://github.com/hidewood/hidewood/blob/main/README.zh-CN.md) · [技术博客](https://hidewood.github.io/)
