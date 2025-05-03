# 用户认证模块 API 文档

本文档详细描述了 Flask 版本后端的用户认证模块 API 接口及其在 Postman 中的测试用例。

## 目录

1. [用户注册](#用户注册)
2. [用户登录](#用户登录)
3. [获取用户信息](#获取用户信息)
4. [更新用户头像](#更新用户头像)
5. [更新用户邮箱](#更新用户邮箱)
6. [获取用户收藏的文章](#获取用户收藏的文章)

## 用户注册

### 接口信息

- **URL**: `/api/auth/register`
- **方法**: `POST`
- **描述**: 注册新用户
- **请求体**: JSON

### 请求参数

| 参数名          | 类型   | 必填 | 描述                           |
| --------------- | ------ | ---- | ------------------------------ |
| username        | string | 是   | 用户名，长度为3-20个字符       |
| email           | string | 是   | 电子邮箱，必须是有效的邮箱格式 |
| password        | string | 是   | 密码，长度至少为6个字符        |
| confirmPassword | string | 是   | 确认密码，必须与密码一致       |

### 响应

#### 成功响应 (200 OK)

```json
{
    "code": 0,
    "message": "User registered successfully",
    "data": {
        "user": {
            "user_id": 1,
            "username": "testuser",
            "email": "test@example.com",
            "avatar": "default_avatar.jpg"
        },
        "token": "user-1-1620000000"
    }
}
```

#### 错误响应

- **用户名已存在** (400 Bad Request)

```json
{
    "code": 1,
    "message": "Username already exists",
    "data": null
}
```

- **邮箱已存在** (400 Bad Request)

```json
{
    "code": 1,
    "message": "Email already exists",
    "data": null
}
```

- **密码不匹配** (400 Bad Request)

```json
{
    "code": 1,
    "message": "Passwords do not match",
    "data": null
}
```

### Postman 测试

1. 打开 Postman
2. 创建新请求
3. 设置请求方法为 `POST`
4. 输入 URL: `http://localhost:5000/api/auth/register`
5. 选择 Body 选项卡，选择 raw，设置类型为 JSON
6. 输入请求体:

```json
{
    "username": "testuser1",
    "email": "test1@example.com",
    "password": "password123",
    "confirmPassword": "password123"
}
```

7. 点击 Send 按钮发送请求

## 用户登录

### 接口信息

- **URL**: `/api/auth/login`
- **方法**: `POST`
- **描述**: 用户登录
- **请求体**: JSON

### 请求参数

| 参数名   | 类型   | 必填 | 描述   |
| -------- | ------ | ---- | ------ |
| username | string | 是   | 用户名 |
| password | string | 是   | 密码   |

### 响应

#### 成功响应 (200 OK)

```json
{
    "code": 0,
    "message": "Login successful",
    "data": {
        "user": {
            "user_id": 1,
            "username": "testuser",
            "email": "test@example.com",
            "avatar": "default_avatar.jpg"
        },
        "token": "user-1-1620000000"
    }
}
```

#### 错误响应

- **用户名不存在** (401 Unauthorized)

```json
{
    "code": 1,
    "message": "Invalid username or password",
    "data": null
}
```

- **密码错误** (401 Unauthorized)

```json
{
    "code": 1,
    "message": "Invalid username or password",
    "data": null
}
```

### Postman 测试

1. 打开 Postman
2. 创建新请求
3. 设置请求方法为 `POST`
4. 输入 URL: `http://localhost:5000/api/auth/login`
5. 选择 Body 选项卡，选择 raw，设置类型为 JSON
6. 输入请求体:

```json
{
    "username": "testuser1",
    "password": "password123"
}
```

7. 点击 Send 按钮发送请求

## 获取用户信息

### 接口信息

- **URL**: `/api/user/{user_id}`
- **方法**: `GET`
- **描述**: 获取用户信息
- **URL 参数**: user_id - 用户 ID

### 响应

#### 成功响应 (200 OK)

```json
{
    "code": 0,
    "message": "User information retrieved successfully",
    "data": {
        "user": {
            "user_id": 1,
            "username": "testuser",
            "email": "test@example.com",
            "avatar": "default_avatar.jpg"
        }
    }
}
```

#### 错误响应

- **用户不存在** (404 Not Found)

```json
{
    "code": 1,
    "message": "User not found",
    "data": null
}
```

### Postman 测试

1. 打开 Postman
2. 创建新请求
3. 设置请求方法为 `GET`
4. 输入 URL: `http://localhost:5000/api/user/1` (替换 `1` 为实际的用户 ID)
5. 点击 Send 按钮发送请求

## 更新用户头像

### 接口信息

- **URL**: `/api/user/avatar`
- **方法**: `POST`
- **描述**: 更新用户头像
- **请求体**: form-data

### 请求参数

| 参数名  | 类型   | 必填 | 描述                                          |
| ------- | ------ | ---- | --------------------------------------------- |
| user_id | string | 是   | 用户 ID                                       |
| avatar  | file   | 是   | 头像文件，支持 png, jpg, jpeg, gif, webp 格式 |

### 响应

#### 成功响应 (200 OK)

```json
{
    "code": 0,
    "message": "Avatar updated successfully",
    "data": {
        "avatar_url": "/uploads/avatars/avatar_1_abc123.jpg"
    }
}
```

#### 错误响应

- **用户不存在** (404 Not Found)

```json
{
    "code": 1,
    "message": "User not found",
    "data": null
}
```

- **文件类型不支持** (400 Bad Request)

```json
{
    "code": 1,
    "message": "Invalid file type. Allowed types: png, jpg, jpeg, gif, webp",
    "data": null
}
```

### Postman 测试

1. 打开 Postman
2. 创建新请求
3. 设置请求方法为 `POST`
4. 输入 URL: `http://localhost:5000/api/user/avatar`
5. 选择 Body 选项卡，选择 form-data
6. 添加键值对:
   - Key: `user_id`, Value: `1` (替换为实际的用户 ID), Type: Text
   - Key: `avatar`, Value: [选择文件], Type: File
7. 点击 Send 按钮发送请求

## 更新用户邮箱

### 接口信息

- **URL**: `/api/user/email`
- **方法**: `PUT`
- **描述**: 更新用户邮箱
- **请求体**: JSON

### 请求参数

| 参数名    | 类型   | 必填 | 描述                   |
| --------- | ------ | ---- | ---------------------- |
| user_id   | number | 是   | 用户 ID                |
| new_email | string | 是   | 新邮箱地址             |
| password  | string | 是   | 用户密码，用于验证身份 |

### 响应

#### 成功响应 (200 OK)

```json
{
    "code": 0,
    "message": "Email updated successfully",
    "data": {}
}
```

#### 错误响应

- **用户不存在** (404 Not Found)

```json
{
    "code": 1,
    "message": "User not found",
    "data": null
}
```

- **密码错误** (401 Unauthorized)

```json
{
    "code": 1,
    "message": "Invalid password",
    "data": null
}
```

- **邮箱已存在** (400 Bad Request)

```json
{
    "code": 1,
    "message": "Email already exists",
    "data": null
}
```

### Postman 测试

1. 打开 Postman
2. 创建新请求
3. 设置请求方法为 `PUT`
4. 输入 URL: `http://localhost:5000/api/user/email`
5. 选择 Body 选项卡，选择 raw，设置类型为 JSON
6. 输入请求体:

```json
{
    "user_id": 1,
    "new_email": "newemail@example.com",
    "password": "password123"
}
```

7. 点击 Send 按钮发送请求

## 获取用户收藏的文章

### 接口信息

- **URL**: `/api/user/{user_id}/favorites`
- **方法**: `GET`
- **描述**: 获取用户收藏的文章列表
- **URL 参数**: user_id - 用户 ID

### 响应

#### 成功响应 (200 OK)

```json
{
    "code": 0,
    "message": "Favorites retrieved successfully",
    "data": {
        "favorites": [
            {
                "article_id": 1,
                "title": "测试文章",
                "content": "这是一篇测试文章",
                "user_id": 2,
                "author": "testuser2",
                "location_id": 1,
                "popularity": 10,
                "evaluation": 4.5,
                "image_url": "/uploads/images/image123.jpg",
                "video_url": "/uploads/videos/video123.mp4",
                "created_at": "2023-05-01T12:00:00Z",
                "updated_at": "2023-05-01T12:00:00Z",
                "favorited_at": "2023-05-02T12:00:00Z"
            }
        ]
    }
}
```

#### 错误响应

- **用户不存在** (404 Not Found)

```json
{
    "code": 1,
    "message": "User not found",
    "data": null
}
```

### Postman 测试

1. 打开 Postman
2. 创建新请求
3. 设置请求方法为 `GET`
4. 输入 URL: `http://localhost:5000/api/user/1/favorites` (替换 `1` 为实际的用户 ID)
5. 点击 Send 按钮发送请求

## 完整的 Postman 测试流程

以下是一个完整的测试流程，按照顺序执行可以测试用户认证模块的所有功能：

### 1. 注册新用户

```
POST http://localhost:5000/api/auth/register
Content-Type: application/json

{
    "username": "testuser1",
    "email": "test1@example.com",
    "password": "password123",
    "confirmPassword": "password123"
}
```

### 2. 登录

```
POST http://localhost:5000/api/auth/login
Content-Type: application/json

{
    "username": "testuser1",
    "password": "password123"
}
```

### 3. 获取用户信息

```
GET http://localhost:5000/api/user/1
```

### 4. 更新用户头像

```
POST http://localhost:5000/api/user/avatar
Content-Type: multipart/form-data

user_id: 1
avatar: [选择文件]
```

### 5. 更新用户邮箱

```
PUT http://localhost:5000/api/user/email
Content-Type: application/json

{
    "user_id": 1,
    "new_email": "newemail@example.com",
    "password": "password123"
}
```

### 6. 获取用户收藏的文章

```
GET http://localhost:5000/api/user/1/favorites
```
