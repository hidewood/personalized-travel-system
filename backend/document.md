# 后端设计
后端目录结构示意图：
---

### **核心目录结构示意图**
```markdown
travel_system_backend/
├── app/                     # 主应用模块
│   ├── __init__.py         # 应用工厂函数
│   ├── config.py           # 全局配置类（开发/生产环境）
│   │
│   ├── auth/               # 用户认证模块（蓝图）
│   │   ├── routes.py       # 登录/注册/权限控制接口
│   │   └── models.py       # 用户模型（含偏好标签字段）
│   │
│   ├── recommendation/     # 推荐模块（蓝图）
│   │   ├── algorithms/     # 推荐算法实现
│   │   │   └── hybrid_sort.py  # 混合排序算法（热度+评分+兴趣） 
│   │   └── routes.py       # 推荐接口
│   │
│   ├── navigation/         # 路线规划模块（蓝图）
│   │   ├── graph/         # 图数据结构（含Dijkstra算法）
│   │   ├── services/      # 地图API集成（高德/Google Maps）
│   │   └── routes.py      # 路径规划接口
│   │
│   ├── diary/             # 旅游日记模块（蓝图）
│   │   ├── compressors/   # 无损压缩算法实现
│   │   └── routes.py      # 日记CRUD接口
│   │
│   ├── common/            # 公共组件
│   │   ├── middleware.py  # 鉴权中间件
│   │   └── utils.py       # 日志/异常处理工具
│   │
│   ├── static/            # 静态资源（AIGC生成的动画等）
│   └── templates/         # 邮件模板（可选）
│
├── migrations/            # 数据库迁移脚本
├── tests/                 # 测试套件
│   ├── test_auth.py       # 用户模块测试
│   └── test_routes.py     # API接口测试
│
├── instance/              # 实例文件夹（本地配置/数据库）
├── requirements.txt       # 依赖清单（含flask-sqlalchemy等）
└── run.py                 # 启动入口（集成flask-cli）
```

---


# 一：虚拟环境配置  
1. 安装虚拟环境    py -3 -m venv .venv / python -m venv env
2. 激活虚拟环境    .venv\Scripts\activate  / git bash：. env/Scripts/activate
3. 安装flask      pip install Flask
4. 运行flask文件  flask --app xxx run --debug
5. 退出虚拟环境    deactivate





