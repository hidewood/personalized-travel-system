# 个性化旅游系统 API 文档

## 1. 认证API
### 用户注册
请求方法 : POST URL : http://localhost:5000/api/auth/register Headers : Content-Type: application/json 
Body：
{
    "username": "hide",
    "email": "hide@qq.com",
    "password": "hide123456",
    "confirmPassword": "hide123456"
}

响应：
{
    "message": "User registered successfully",
    "token": "user-1-1746068598",
    "user": {
        "email": "hide@qq.com",
        "id": 1,
        "username": "hide"
    }
}

### 2. 用户登录测试样例
请求方法 : POST URL : http://localhost:5000/api/auth/login 
Headers : Content-Type: application/json 

Body：
{
    "email": "hide@qq.com",
    "password": "hide123456"
}

响应：
{
    "message": "Login successful",
    "token": "user-1-1746068784",
    "user": {
        "email": "hide@qq.com",
        "id": 1,
        "username": "hide"
    }
}

### 3. 用户信息模块测试样例
请求方法 : GET URL : http://localhost:5000/api/user/1 
Headers : Authorization : Bearer user-1-1746068598（{{token}}）

响应：
{
    "avatar": null,
    "email": "hide@qq.com",
    "id": 1,
    "username": "hide"
}

### 4. 头像更新测试样例
请求方法 : POST URL : http://localhost:5000/api/user/avatar 
Headers : 
Content-Type: multipart/form-data
Authorization: Bearer {{token}}

Body :
- form-data参数:
  - user_id: 1
  - avatar: (选择图片文件)

响应：
{
    "avatar_url": "/static/avatars/avatar_1_20250501111625.jpg",
    "message": "Avatar updated successfully"
}