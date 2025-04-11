# 后端设计
后端目录结构示意图：
---

### **核心目录结构示意图**
```markdown
travel_system_backend/
│
├── app/
│   ├── __init__.py               # 应用工厂函数
│   ├── config.py                # 全局配置（开发/生产环境）
│   │
│   ├── modules/                  # 功能模块（蓝图集合）
│   │   ├── user/                 # 用户信息模块
│   │   │   ├── auth/            # 认证子模块
│   │   │   │   ├── routes.py    # 登录/注册接口
│   │   │   │   ├── models.py    # 用户基础模型
│   │   │   │   └── schemas.py   # 请求数据校验
│   │   │   │
│   │   │   └── profile/         # 个人信息子模块
│   │   │       ├── routes.py    # 密码/偏好/签名接口
│   │   │       ├── services.py  # 业务逻辑
│   │   │       └── schemas.py   # 数据校验
│   │   │
│   │   ├── recommendation/      # 推荐模块
│   │   │   ├── algorithms/      # 算法实现
│   │   │   │   └── hybrid_sort.py
│   │   │   ├── routes.py        # 推荐接口
│   │   │   └── models.py        # 推荐数据模型
│   │   │
│   │   ├── navigation/          # 路线规划模块
│   │   │   ├── graph/           # 图算法
│   │   │   ├── services/        # 地图API集成
│   │   │   └── routes.py        # 路径规划接口
│   │   │
│   │   └── diary/               # 旅游日记模块
│   │       ├── compressors/     # 压缩算法
│   │       └── routes.py        # 日记CRUD接口
│   │
│   ├── common/                  # 公共组件
│   │   ├── middleware.py        # 鉴权中间件
│   │   └── utils.py             # 日志/异常处理
│   │
│   ├── static/                  # 静态资源
│   │   ├── user_tags.json       # 用户偏好标签库
│   │   └── aigc/                # AI生成内容
│   │
│   └── templates/               # 邮件模板
│       └── user/                # 用户相关模板
│           ├── password_reset.html
│           └── welcome.html
│
├── migrations/                  # 数据库迁移脚本
│   └── versions/               # Alembic迁移版本
│
├── tests/                       # 测试套件
│   ├── modules/
│   │   ├── user/                # 用户模块测试
│   │   │   ├── test_auth.py     # 认证测试
│   │   │   └── test_profile.py  # 信息修改测试
│   │   │
│   │   ├── recommendation/      # 推荐模块测试
│   │   └── navigation/          # 导航模块测试
│   │
│   └── conftest.py              # 测试全局配置
│
├── instance/                    # 实例配置（本地数据库）
├── requirements.txt             # 依赖清单
└── run.py                       # 启动入口（支持热重载）
```

---


# 一：虚拟环境配置  
1. 安装虚拟环境    py -3 -m venv .venv / python -m venv env
2. 激活虚拟环境    .venv\Scripts\activate  / git bash：. env/Scripts/activate
3. 安装flask      pip install Flask
4. 运行flask文件  flask --app xxx run --debug
5. 退出虚拟环境    deactivate

# 




