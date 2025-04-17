以下是针对后端API的Postman测试样例集合，包含注册、登录和错误场景测试：

### 1. 用户注册测试
**请求方法**: POST  
**URL**: `http://localhost:5000/api/auth/register`  
**Headers**:  
```
Content-Type: application/json
```

**测试用例1 - 成功注册**:
```json
{
    "username": "testuser1",
    "email": "test1@example.com",
    "password": "Test123!",
    "confirmPassword": "Test123!"
}
```
*预期响应*: 状态码201，包含用户信息

**测试用例2 - 密码不匹配**:
```json
{
    "username": "testuser2",
    "email": "test2@example.com",
    "password": "Test123!",
    "confirmPassword": "Different123!"
}
```
*预期响应*: 状态码400，错误信息"Passwords do not match"

**测试用例3 - 邮箱已存在**:
```json
{
    "username": "testuser3",
    "email": "test1@example.com",  // 使用已注册邮箱
    "password": "Test123!",
    "confirmPassword": "Test123!"
}
```
*预期响应*: 状态码400，错误信息"Email already exists"

### 2. 用户登录测试
**请求方法**: POST  
**URL**: `http://localhost:5000/api/auth/login`  
**Headers**:  
```
Content-Type: application/json
```

**测试用例1 - 成功登录**:
```json
{
    "email": "test1@example.com",
    "password": "Test123!"
}
```
*预期响应*: 状态码200，包含token和用户信息

**测试用例2 - 错误密码**:
```json
{
    "email": "test1@example.com",
    "password": "WrongPassword!"
}
```
*预期响应*: 状态码401，错误信息"Invalid email or password"

**测试用例3 - 不存在的邮箱**:
```json
{
    "email": "notexist@example.com",
    "password": "Test123!"
}
```
*预期响应*: 状态码401，错误信息"Invalid email or password"

### 3. 用户信息获取测试
**请求方法**: GET  
**URL**: `http://localhost:5000/api/auth/me`  
**Headers**:  
```
Content-Type: application/json
Authorization: Bearer {{token}}  // 使用登录返回的token
```

**测试用例1 - 有效token**:
*预期响应*: 状态码200，包含用户信息

**测试用例2 - 无效token**:
```
Authorization: Bearer invalidtoken123
```
*预期响应*: 状态码401，错误信息"Invalid token"

### 使用说明
1. 在Postman中创建新集合"Travel System API Tests"
2. 按照上述用例创建请求
3. 使用环境变量保存token（登录成功后提取token保存到变量）
4. 测试顺序建议：先注册 → 登录 → 获取信息

这些测试覆盖了主要业务场景和错误情况，可以根据需要添加更多边界测试用例。