# 利用postman测试登录注册界面的功能

### 1. 首先确保后端服务正在运行
```bash
python backend/app.py
```
服务应该运行在 `http://localhost:5000`

### 2. Postman测试步骤

#### 测试注册接口
1. 新建一个POST请求
2. URL填写: `http://localhost:5000/api/auth/register`
3. 选择"Body" -> "raw" -> "JSON"
4. 输入测试数据:
```json
{
    "username": "testuser",
    "email": "test@example.com",
    "password": "test123"
}
```
5. 点击"Send"按钮

预期响应 (状态码201):
```json
{
    "message": "User registered successfully"
}
```

#### 测试登录接口
1. 新建一个POST请求
2. URL填写: `http://localhost:5000/api/auth/login` 
3. 选择"Body" -> "raw" -> "JSON"
4. 输入刚才注册的账号:
```json
{
    "username": "testuser",
    "password": "test123"
}
```
5. 点击"Send"按钮

预期响应 (状态码200):
```json
{
    "message": "Login successful",
    "user": {
        "username": "testuser",
        "email": "test@example.com"
    }
}
```

### 3. 常见测试用例

#### 测试缺失字段
```json
{
    "username": "testuser",
    "email": "test@example.com"
    // 缺少password字段
}
```
预期响应 (状态码400):
```json
{
    "error": "Missing required fields"
}
```

#### 测试重复用户名
用已存在的用户名注册:
```json
{
    "username": "testuser",
    "email": "new@example.com",
    "password": "test123"
}
```
预期响应 (状态码400):
```json
{
    "error": "Username already exists"
}
```

#### 测试错误密码
```json
{
    "username": "testuser",
    "password": "wrongpassword"
}
```
预期响应 (状态码401):
```json
{
    "error": "Invalid username or password"
}
```

### 4. 创建Postman测试集合建议

1. 在Postman中创建一个新集合"Travel System API"
2. 添加上述所有测试请求
3. 可以为每个请求添加测试脚本，自动验证响应状态码和内容
4. 可以设置环境变量存储token等信息(当你后续添加JWT认证时)

这样你就可以方便地重复测试API接口了。如果有任何测试不通过的情况，可以根据错误信息检查后端代码。