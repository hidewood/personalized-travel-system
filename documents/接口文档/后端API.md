# 个性化旅游系统 API 文档

## 1. 认证API，注册登录模块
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

### 用户登录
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

## 2. 用户信息模块
### 返回用户信息
请求方法 : GET URL : http://localhost:5000/api/user/1 
Headers : Authorization : Bearer user-1-1746068598（{{token}}）

响应：
{
    "avatar": null,
    "email": "hide@qq.com",
    "id": 1,
    "username": "hide"
}

### 头像更新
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

### 用户名更新
1. 获取有效token
- 在Postman中创建新请求
- 方法选择POST
- URL输入： http://localhost:5000/api/auth/login
- Headers中添加： Content-Type: application/json
- Body选择raw，JSON格式，输入：
{
    "email": "hide@qq.com",
    "password": "hide123456"
}

- 发送请求，复制返回的token值

2. 测试用户名更新
- 创建新请求
- 方法选择PUT
- URL输入： http://localhost:5000/api/user/username
- Headers中添加：
  - Content-Type: application/json
  - Authorization: Bearer [上一步获取的token]
- Body选择raw，JSON格式，输入：
{
    "user_id": 1,
    "new_username": "new_username",
    "password": "hide123456"
}

### 收藏功能
#### 1. 获取收藏列表
请求方法 : GET URL : http://localhost:5000/api/user/favorites
Headers : Authorization: Bearer {{token}}

响应：
{
    "favorites": [
        {
            "id": 1,
            "type": "景点",
            "name": "故宫",
            "image_url": "/static/images/故宫.jpg"
        },
        {
            "id": 2,
            "type": "学校",
            "name": "清华大学",
            "image_url": "/static/images/清华大学.jpg"
        }
    ]
}

#### 2. 添加收藏
请求方法 : POST URL : http://localhost:5000/api/user/favorites
Headers : 
  Content-Type: application/json
  Authorization: Bearer {{token}}

Body：
{
    "item_id": 1,
    "item_type": "景点"
}

响应：
{
    "message": "收藏成功",
    "favorite_id": 3
}

#### 3. 取消收藏
请求方法 : DELETE URL : http://localhost:5000/api/user/favorites
Headers : 
  Content-Type: application/json
  Authorization: Bearer {{token}}

Body：
{
    "favorite_id": 3
}

响应：
{
    "message": "取消收藏成功"
}

## 3. 日志模块
### 1. 创建日志
#### 接口信息
- **路径**：`/journals`
- **方法**：`POST`
- **功能**：创建新的旅游日志，支持上传图片和视频，同时对日志内容进行压缩并建立索引。

#### 请求参数
使用 `multipart/form-data` 格式：
| 参数名 | 类型 | 是否必填 | 描述 |
| ---- | ---- | ---- | ---- |
| `title` | 字符串 | 是 | 日志标题，最大长度 100 字符 |
| `location` | 字符串 | 是 | 旅游地点，最大长度 100 字符 |
| `content` | 字符串 | 是 | 日志内容 |
| `user_id` | 整数 | 是 | 创建日志的用户 ID |
| `images` | 文件数组 | 否 | 图片文件，支持格式：`png`, `jpg`, `jpeg`, `gif` |
| `videos` | 文件数组 | 否 | 视频文件，支持格式：`mp4`, `mov` |

#### 请求示例
```plaintext
POST http://localhost:5000/api/journals
Content-Type: multipart/form-data

title=我的旅行日志
location=北京
content=这次旅行太棒了！
user_id=1
images=@/path/to/image1.jpg
images=@/path/to/image2.png
videos=@/path/to/video.mp4
```

#### 响应参数
| 参数名 | 类型 | 描述 |
| ---- | ---- | ---- |
| `message` | 字符串 | 操作结果提示信息 |
| `journal_id` | 整数 | 新创建日志的 ID |

#### 响应示例
```json
{
    "message": "Journal created successfully",
    "journal_id": 1
}
```

#### 状态码说明
| 状态码 | 描述 |
| ---- | ---- |
| 201 | 日志创建成功 |
| 500 | 服务器内部错误 |

### 2. 搜索日志
#### 接口信息
- **路径**：`/journals/search`
- **方法**：`GET`
- **功能**：根据关键词搜索旅游日志。

#### 请求参数
| 参数名 | 类型 | 是否必填 | 描述 |
| ---- | ---- | ---- | ---- |
| `q` | 字符串 | 是 | 搜索关键词 |

#### 请求示例
```plaintext
GET http://localhost:5000/api/journals/search?q=北京
```

#### 响应参数
| 参数名 | 类型 | 描述 |
| ---- | ---- | ---- |
| `count` | 整数 | 搜索结果数量 |
| `results` | 数组 | 搜索结果列表，每个元素包含 `id`、`title` 和 `highlight` |

#### 响应示例
```json
{
    "count": 1,
    "results": [
        {
            "id": 1,
            "title": "我的旅行日志",
            "highlight": "这次<em>旅行</em>太棒了！"
        }
    ]
}
```

#### 状态码说明
| 状态码 | 描述 |
| ---- | ---- |
| 200 | 搜索成功 |
| 400 | 缺少搜索关键词 |
| 500 | 服务器内部错误 |

### 3. 获取用户所有日志
#### 接口信息
- **路径**：`/journals`
- **方法**：`GET`
- **功能**：获取指定用户的所有旅游日志。

#### 请求参数
| 参数名 | 类型 | 是否必填 | 描述 |
| ---- | ---- | ---- | ---- |
| `user_id` | 整数 | 是 | 用户 ID |

#### 请求示例
```plaintext
GET http://localhost:5000/api/journals?user_id=1
```

#### 响应参数
返回日志数组，每个日志对象包含以下字段：
| 参数名 | 类型 | 描述 |
| ---- | ---- | ---- |
| `id` | 整数 | 日志 ID |
| `title` | 字符串 | 日志标题 |
| `location` | 字符串 | 旅游地点 |
| `created_at` | 字符串 | 日志创建时间，ISO 格式 |
| `images` | 数组 | 图片文件路径数组 |
| `videos` | 数组 | 视频文件路径数组 |

#### 响应示例
```json
[
    {
        "id": 1,
        "title": "我的旅行日志",
        "location": "北京",
        "created_at": "2025-04-19T12:33:33",
        "images": [
            "uploads/image1.jpg",
            "uploads/image2.png"
        ],
        "videos": [
            "uploads/video.mp4"
        ]
    }
]
```

#### 状态码说明
| 状态码 | 描述 |
| ---- | ---- |
| 200 | 获取成功 |
| 400 | 缺少 `user_id` 参数 |
| 500 | 服务器内部错误 |

### 4. 获取单个日志详情
#### 接口信息
- **路径**：`/journals/<int:journal_id>`
- **方法**：`GET`
- **功能**：获取指定 ID 的旅游日志详情，并更新日志的浏览量。

#### 请求参数
无查询参数，通过路径参数传递 `journal_id`。

#### 请求示例
```plaintext
GET http://localhost:5000/api/journals/1
```

#### 响应参数
| 参数名 | 类型 | 描述 |
| ---- | ---- | ---- |
| `id` | 整数 | 日志 ID |
| `title` | 字符串 | 日志标题 |
| `content` | 字符串 | 日志内容，若有压缩则解压后返回 |
| `location` | 字符串 | 旅游地点 |
| `created_at` | 字符串 | 日志创建时间，ISO 格式 |
| `images` | 数组 | 图片文件路径数组 |
| `videos` | 数组 | 视频文件路径数组 |

#### 响应示例
```json
{
    "id": 1,
    "title": "我的旅行日志",
    "content": "这次旅行太棒了！",
    "location": "北京",
    "created_at": "2025-04-19T12:33:33",
    "images": [
        "uploads/image1.jpg",
        "uploads/image2.png"
    ],
    "videos": [
        "uploads/video.mp4"
    ]
}
```

#### 状态码说明
| 状态码 | 描述 |
| ---- | ---- |
| 200 | 获取成功 |
| 404 | 日志不存在 |

### 5. 为日志评分
#### 接口信息
- **路径**：`/journals/<int:journal_id>/rating`
- **方法**：`PUT`
- **功能**：为指定 ID 的旅游日志评分，更新日志的平均评分和评分人数。

#### 请求参数
使用 `application/json` 格式：
| 参数名 | 类型 | 是否必填 | 描述 |
| ---- | ---- | ---- | ---- |
| `user_id` | 整数 | 是 | 评分用户ID |
| `score` | 浮点数 | 是 | 评分，范围 0 - 5 |

#### 测试用例
1. 正常评分
   - 请求:
     ```json
     {
         "user_id": 1,
         "score": 4.5
     }
     ```
   - 预期响应:
     ```json
     {
         "average_rating": 4.5,
         "total_raters": 1
     }
     ```
   - 状态码: 200

2. 重复评分(同一用户对同一日志多次评分)
   - 请求:
     ```json
     {
         "user_id": 1,
         "score": 3.5
     }
     ```
   - 预期响应:
     ```json
     {
         "average_rating": 3.8,
         "total_raters": 5
     }
     ```
   - 状态码: 200

3. 无效评分(评分超出范围)
   - 请求:
     ```json
     {
         "user_id": 1,
         "score": 6.0
     }
     ```
   - 预期响应:
     ```json
     {
         "message": "评分必须在0-5之间"
     }
     ```
   - 状态码: 400

4. 缺少必要参数
   - 请求:
     ```json
     {
         "user_id": 1
     }
     ```
   - 预期响应:
     ```json
     {
         "message": "缺少score参数"
     }
     ```
   - 状态码: 400

5. 不存在的日志
   - 请求:
     ```json
     {
         "user_id": 1,
         "score": 4.0
     }
     ```
   - 预期响应:
     ```json
     {
         "message": "日志不存在"
     }
     ```
   - 状态码: 404

