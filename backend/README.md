# 个性化旅游系统后端

这是个性化旅游系统的Flask后端，支持路径规划、文章分享、地点推荐等功能。

## 功能特点

### 路径规划
- 单目的地路径规划
- 多目的地路径规划（使用Held-Karp和模拟退火算法）
- 多种规划策略（最短距离、最短时间、可骑行优先）
- 拥挤度感知路径规划

### 地点管理
- 地点浏览和搜索
- 个性化地点推荐
- 地点浏览计数

### 文章系统
- 文章创建、编辑和删除
- 文章内容压缩（使用Huffman编码）
- 文章评分和推荐
- 文章内容搜索（使用Boyer-Moore算法）

### 用户系统
- 用户注册和登录
- 个人中心

## 技术栈

- Flask：Web框架
- SQLAlchemy：ORM
- PyMySQL：MySQL连接器
- Flask-Migrate：数据库迁移
- Flask-CORS：跨域资源共享

## 项目结构

```
backend/
├── models/             # 数据模型
│   ├── article.py      # 文章模型
│   ├── location.py     # 地点模型
│   ├── path_planning.py # 路径规划模型
│   └── user.py         # 用户模型
├── routes/             # API路由
│   ├── article.py      # 文章路由
│   ├── location.py     # 地点路由
│   ├── path.py         # 路径规划路由
│   └── user.py         # 用户路由
├── services/           # 业务逻辑
│   ├── article_service.py      # 文章服务
│   ├── article_score_service.py # 文章评分服务
│   └── path_planning_service.py # 路径规划服务
├── utils/              # 工具函数
│   ├── boyer_moore_chinese.py  # 中文Boyer-Moore算法
│   ├── held_karp.py            # Held-Karp算法
│   ├── location_based_recommend.py # 基于位置的推荐
│   ├── priority_queue.py       # 优先队列
│   ├── simulated_annealing.py  # 模拟退火算法
│   ├── sorting.py              # 排序算法
│   └── user_based_cf.py        # 基于用户的协同过滤
├── scripts/            # 脚本
│   └── db_migration.py # 数据库迁移脚本
├── app.py              # 应用入口
└── config.py           # 配置文件
```

## 安装和运行

1. 配置环境
   - 安装 Python 3.10 及以上版本。
   - 使用命令 python -m venv venv 创建虚拟环境。
   - 激活虚拟环境：
     - Windows：venv\Scripts\activate
     - macOS/Linux：source venv/bin/activate

2. 安装依赖
   - 执行命令 pip install -r requirements.txt 安装项目依赖。(需要在虚拟环境下执行)

3. 配置数据库
   - 创建MySQL数据库：
     ```
     mysql -u root -p -e "CREATE DATABASE travel_system CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
     ```
   - 创建`.env`文件，添加以下内容：
     ```
     DATABASE_URL=mysql+pymysql://username:password@localhost/travel_system
     SECRET_KEY=your-secret-key
     ```

4. 初始化数据库
   - 初始化迁移：
     ```
     flask db init
     ```
   - 创建迁移脚本：
     ```
     flask db migrate -m "Initial migration"
     ```
   - 应用迁移：
     ```
     flask db upgrade
     ```

5. 从Java版本导入数据（可选）
   - 配置Java数据库连接信息：
     ```
     # 在.env文件中添加
     JAVA_DB_HOST=localhost
     JAVA_DB_USER=root
     JAVA_DB_PASSWORD=123456
     JAVA_DB_NAME=study_tour_system
     ```
   - 运行迁移脚本：
     ```
     python scripts/db_migration.py
     ```

6. 运行应用
   ```
   flask run
   ```

## 解决数据库迁移问题

如果遇到数据库迁移问题，可以尝试以下步骤：

1. 首先确认模型中已经添加了新的字段
2. 将数据库迁移状态标记为最新版本：
   ```
   flask db stamp head
   ```
3. 生成新的迁移脚本：
   ```
   flask db migrate -m "Add new fields"
   ```
4. 应用迁移：
   ```
   flask db upgrade
   ```

## API文档

### 地点API
- `GET /api/locations` - 获取所有地点
- `GET /api/locations/recommend/<user_id>` - 获取推荐地点
- `GET /api/locations/query` - 查询地点
- `POST /api/locations/browse/<location_id>` - 更新浏览计数
- `GET /api/locations/browse/<location_id>` - 获取浏览计数

### 路径规划API
- `POST /api/path/plan` - 规划路径
- `GET /api/path/vertices` - 获取所有顶点
- `GET /api/path/edges` - 获取所有边
- `GET/POST /api/path/spots` - 获取附近景点

### 文章API
- `POST /api/articles` - 添加文章
- `GET /api/articles/<article_id>` - 获取文章
- `PUT /api/articles/<article_id>` - 更新文章
- `DELETE /api/articles/<article_id>` - 删除文章
- `GET /api/articles/recommend/<user_id>` - 获取推荐文章
- `GET /api/articles/content/<article_id>` - 获取文章内容
- `POST /api/articles/update_popularity/<article_id>` - 更新文章人气
- `GET /api/articles/getArticleByTitle` - 按标题搜索文章
- `GET /api/articles/getArticleByLocation` - 按地点搜索文章
- `POST /api/articles/search_word` - 在文章内容中搜索关键词

### 文章评分API
- `POST /api/article_score/set_score` - 设置文章评分
- `GET /api/article_score/get_average_score/<article_id>` - 获取文章平均评分

## 算法说明

### 路径规划算法
- **Dijkstra算法**：用于单目的地路径规划
- **Held-Karp算法**：用于小规模多目的地路径规划（≤10个点）
- **模拟退火算法**：用于大规模多目的地路径规划（>10个点）

### 推荐算法
- **基于位置的推荐**：根据用户浏览历史推荐地点
- **协同过滤**：根据用户评分推荐文章

### 文本处理算法
- **Huffman编码**：用于文章内容压缩
- **Boyer-Moore算法**：用于文章内容搜索
