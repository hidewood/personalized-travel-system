### **核心目录结构**
```markdown
backend/
├── app.py              # 应用入口点，创建Flask应用实例
├── config.py           # 配置文件，包含数据库连接等配置
├── models/             # 数据模型定义
│   └── user.py         # 用户模型
├── routes/             # 路由和视图函数
│   └── auth.py         # 认证相关路由(登录/注册)
└── utils/              # 工具函数
    └── database.py     # 数据库实例
```
