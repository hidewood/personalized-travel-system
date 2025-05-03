# AI 生成模块 API 文档

本文档详细描述了 Flask 版本后端的 AI 生成模块 API 接口及其在 Postman 中的测试用例。

## 目录

1. [生成旅游计划](#生成旅游计划)
2. [生成文章摘要](#生成文章摘要)
3. [生成地点描述](#生成地点描述)
4. [生成旅游建议](#生成旅游建议)

## 生成旅游计划

### 接口信息

- **URL**: `/api/ai/generate_plan`
- **方法**: `POST`
- **描述**: 根据提供的地点和天数生成旅游计划
- **请求体**: JSON

### 请求参数

| 参数名      | 类型    | 必填 | 描述                               |
| ----------- | ------- | ---- | ---------------------------------- |
| locations   | array   | 是   | 地点 ID 数组                       |
| days        | integer | 是   | 旅游天数                           |
| preferences | string  | 否   | 用户偏好，如"美食"、"文化"、"自然" |

### 响应

#### 成功响应 (200 OK)

```json
{
    "code": 0,
    "message": "Travel plan generated successfully",
    "data": {
        "plan": {
            "title": "北京3日文化之旅",
            "days": [
                {
                    "day": 1,
                    "title": "故宫与天安门广场",
                    "schedule": [
                        {
                            "time": "09:00-12:00",
                            "location_id": 1,
                            "location_name": "故宫博物院",
                            "description": "参观中国明清两代的皇家宫殿，感受中国古代建筑的宏伟和历史的厚重。"
                        },
                        {
                            "time": "12:00-13:30",
                            "activity": "午餐",
                            "description": "在附近的老北京餐厅品尝传统美食，如北京烤鸭。"
                        },
                        {
                            "time": "14:00-17:00",
                            "location_id": 2,
                            "location_name": "天安门广场",
                            "description": "参观中国最大的城市广场，感受现代中国的象征。"
                        }
                    ]
                },
                {
                    "day": 2,
                    "title": "长城与颐和园",
                    "schedule": [
                        {
                            "time": "08:00-12:00",
                            "location_id": 3,
                            "location_name": "八达岭长城",
                            "description": "登上中国最著名的古代防御工程，俯瞰壮丽的山脉景观。"
                        },
                        {
                            "time": "12:30-13:30",
                            "activity": "午餐",
                            "description": "在长城附近的餐厅享用当地特色菜。"
                        },
                        {
                            "time": "14:30-17:30",
                            "location_id": 4,
                            "location_name": "颐和园",
                            "description": "游览中国最大的皇家园林，欣赏昆明湖和万寿山的美景。"
                        }
                    ]
                }
            ],
            "tips": [
                "请提前购买故宫门票，每天限量发售。",
                "长城游览建议穿舒适的鞋子，带足饮用水。",
                "颐和园面积较大，可以选择乘坐园内的游船节省时间。"
            ]
        }
    }
}
```

#### 错误响应

- **参数缺失** (400 Bad Request)

```json
{
    "code": 1,
    "message": "Missing required parameters",
    "data": null
}
```

- **地点不存在** (404 Not Found)

```json
{
    "code": 1,
    "message": "One or more locations not found",
    "data": null
}
```

- **天数无效** (400 Bad Request)

```json
{
    "code": 1,
    "message": "Invalid number of days",
    "data": null
}
```

### Postman 测试

1. 打开 Postman
2. 创建新请求
3. 设置请求方法为 `POST`
4. 输入 URL: `http://localhost:5000/api/ai/generate_plan`
5. 选择 Body 选项卡，选择 raw，设置类型为 JSON
6. 输入请求体:

```json
{
    "locations": [1, 2, 3, 4],
    "days": 2,
    "preferences": "文化"
}
```

7. 点击 Send 按钮发送请求

## 生成文章摘要

### 接口信息

- **URL**: `/api/ai/generate_summary`
- **方法**: `POST`
- **描述**: 根据文章 ID 生成文章摘要
- **请求体**: JSON

### 请求参数

| 参数名     | 类型    | 必填 | 描述                          |
| ---------- | ------- | ---- | ----------------------------- |
| article_id | integer | 是   | 文章 ID                       |
| max_length | integer | 否   | 摘要最大长度，默认为 200 字符 |

### 响应

#### 成功响应 (200 OK)

```json
{
    "code": 0,
    "message": "Article summary generated successfully",
    "data": {
        "summary": "这篇文章介绍了北京的主要旅游景点，包括故宫、天安门广场、颐和园和长城。作者分享了自己的游览体验和一些实用的旅行建议，如最佳参观时间、交通方式和门票信息。文章还提到了北京的美食和文化特色，推荐游客尝试北京烤鸭和传统小吃。"
    }
}
```

#### 错误响应

- **参数缺失** (400 Bad Request)

```json
{
    "code": 1,
    "message": "Missing required parameters",
    "data": null
}
```

- **文章不存在** (404 Not Found)

```json
{
    "code": 1,
    "message": "Article not found",
    "data": null
}
```

### Postman 测试

1. 打开 Postman
2. 创建新请求
3. 设置请求方法为 `POST`
4. 输入 URL: `http://localhost:5000/api/ai/generate_summary`
5. 选择 Body 选项卡，选择 raw，设置类型为 JSON
6. 输入请求体:

```json
{
    "article_id": 1,
    "max_length": 200
}
```

7. 点击 Send 按钮发送请求

## 生成地点描述

### 接口信息

- **URL**: `/api/ai/generate_description`
- **方法**: `POST`
- **描述**: 根据地点 ID 生成详细的地点描述
- **请求体**: JSON

### 请求参数

| 参数名      | 类型    | 必填 | 描述                                             |
| ----------- | ------- | ---- | ------------------------------------------------ |
| location_id | integer | 是   | 地点 ID                                          |
| style       | string  | 否   | 描述风格，如"简洁"、"详细"、"文学"，默认为"详细" |
| focus       | string  | 否   | 描述重点，如"历史"、"文化"、"建筑"，默认为综合   |

### 响应

#### 成功响应 (200 OK)

```json
{
    "code": 0,
    "message": "Location description generated successfully",
    "data": {
        "description": "故宫博物院，又称紫禁城，位于北京中轴线的中心，是中国明清两代的皇家宫殿。建成于1420年，占地面积约72万平方米，有大小宫殿七十多座，房屋九千余间，是世界上现存规模最大、保存最完整的木质结构古建筑群。\n\n故宫分为外朝和内廷两部分。外朝以太和殿、中和殿、保和殿三大殿为中心，是皇帝举行大典和处理朝政的地方；内廷以乾清宫、交泰殿、坤宁宫后三宫为中心，是皇帝和后妃居住的地方。\n\n故宫的建筑融合了中国传统的哲学思想和美学观念，体现了中国古代建筑的精髓。其藏品丰富，收藏了大量的珍贵文物，包括绘画、陶瓷、玉器、铜器、珐琅器等，是中国古代文化艺术的宝库。\n\n作为UNESCO世界文化遗产，故宫每年吸引着数以百万计的游客前来参观，是了解中国历史文化的重要窗口。"
    }
}
```

#### 错误响应

- **参数缺失** (400 Bad Request)

```json
{
    "code": 1,
    "message": "Missing required parameters",
    "data": null
}
```

- **地点不存在** (404 Not Found)

```json
{
    "code": 1,
    "message": "Location not found",
    "data": null
}
```

### Postman 测试

1. 打开 Postman
2. 创建新请求
3. 设置请求方法为 `POST`
4. 输入 URL: `http://localhost:5000/api/ai/generate_description`
5. 选择 Body 选项卡，选择 raw，设置类型为 JSON
6. 输入请求体:

```json
{
    "location_id": 1,
    "style": "详细",
    "focus": "历史"
}
```

7. 点击 Send 按钮发送请求

## 生成旅游建议

### 接口信息

- **URL**: `/api/ai/generate_tips`
- **方法**: `POST`
- **描述**: 根据用户偏好和目的地生成旅游建议
- **请求体**: JSON

### 请求参数

| 参数名       | 类型   | 必填 | 描述                                       |
| ------------ | ------ | ---- | ------------------------------------------ |
| location_ids | array  | 是   | 地点 ID 数组                               |
| season       | string | 否   | 旅游季节，如"春季"、"夏季"、"秋季"、"冬季" |
| preferences  | array  | 否   | 用户偏好数组，如["美食", "文化", "自然"]   |
| budget       | string | 否   | 预算水平，如"经济"、"中等"、"豪华"         |

### 响应

#### 成功响应 (200 OK)

```json
{
    "code": 0,
    "message": "Travel tips generated successfully",
    "data": {
        "general_tips": [
            "北京春季气温变化较大，建议携带轻薄外套和保暖衣物。",
            "故宫和长城等热门景点建议提前在网上预订门票，避免排队。",
            "北京交通便利，可以使用地铁和公交车前往大多数景点。",
            "尊重当地文化和习俗，在宗教场所注意着装和行为。"
        ],
        "location_specific_tips": [
            {
                "location_id": 1,
                "location_name": "故宫博物院",
                "tips": [
                    "故宫每周一闭馆（国家法定节假日除外），请合理安排行程。",
                    "故宫面积大，建议穿舒适的鞋子，准备足够的水和零食。",
                    "故宫南门（午门）是入口，北门（神武门）是出口，游览路线一般是从南到北。",
                    "故宫内设有语音导览服务，可以租用了解更多历史文化知识。"
                ]
            },
            {
                "location_id": 3,
                "location_name": "八达岭长城",
                "tips": [
                    "八达岭长城春季游客较少，是避开人群的好时机。",
                    "长城坡度较大，建议量力而行，选择适合自己体力的路段。",
                    "可以乘坐S2线列车或916路公交车前往八达岭长城。",
                    "长城上风大，建议携带防风外套和帽子。"
                ]
            }
        ],
        "food_recommendations": [
            "北京烤鸭：全聚德、大董、便宜坊都是品尝正宗北京烤鸭的好去处。",
            "老北京炸酱面：六必居、老北京炸酱面馆提供传统风味。",
            "豆汁：东来顺、护国寺小吃店有正宗的老北京豆汁。",
            "小吃：护国寺小吃街和王府井小吃街有各种传统北京小吃。"
        ],
        "budget_tips": [
            "住宿：可以选择位于地铁沿线的经济型酒店或青年旅舍，价格适中且交通便利。",
            "餐饮：午餐可以选择大众点评上评分高的平价餐厅，晚餐可以适当享受一些特色美食。",
            "交通：购买北京一卡通，乘坐公共交通可以享受优惠。",
            "购物：王府井大街和秀水街是购买纪念品的好去处，但记得讨价还价。"
        ]
    }
}
```

#### 错误响应

- **参数缺失** (400 Bad Request)

```json
{
    "code": 1,
    "message": "Missing required parameters",
    "data": null
}
```

- **地点不存在** (404 Not Found)

```json
{
    "code": 1,
    "message": "One or more locations not found",
    "data": null
}
```

### Postman 测试

1. 打开 Postman
2. 创建新请求
3. 设置请求方法为 `POST`
4. 输入 URL: `http://localhost:5000/api/ai/generate_tips`
5. 选择 Body 选项卡，选择 raw，设置类型为 JSON
6. 输入请求体:

```json
{
    "location_ids": [1, 3],
    "season": "春季",
    "preferences": ["文化", "美食"],
    "budget": "经济"
}
```

7. 点击 Send 按钮发送请求

## AI 生成技术说明

AI 生成模块使用以下技术和方法：

### 1. 模板生成

对于结构化的内容（如旅游计划），系统使用预定义的模板，结合地点信息和用户偏好，生成个性化的内容。模板包含固定的结构和可变的内容部分，系统根据输入参数填充可变部分。

### 2. 文本摘要

文章摘要生成使用抽取式摘要和生成式摘要相结合的方法：

- **抽取式摘要**：从原文中选择最重要的句子组成摘要。
- **生成式摘要**：基于原文内容生成新的摘要句子，更加流畅和连贯。

### 3. 知识库检索

系统维护了一个关于旅游地点的知识库，包含各地点的历史、文化、建筑特色等信息。生成地点描述时，系统会从知识库中检索相关信息，并根据用户指定的风格和重点进行组织和呈现。

### 4. 规则引擎

旅游建议生成使用规则引擎，根据目的地、季节、用户偏好和预算等因素，应用一系列预定义的规则，生成相应的建议。规则包括天气提示、交通建议、预算控制等方面。

## 完整的 Postman 测试流程

以下是一个完整的测试流程，按照顺序执行可以测试 AI 生成模块的所有功能：

### 1. 生成旅游计划

```
POST http://localhost:5000/api/ai/generate_plan
Content-Type: application/json

{
    "locations": [1, 2, 3, 4],
    "days": 2,
    "preferences": "文化"
}
```

### 2. 生成文章摘要

```
POST http://localhost:5000/api/ai/generate_summary
Content-Type: application/json

{
    "article_id": 1,
    "max_length": 200
}
```

### 3. 生成地点描述

```
POST http://localhost:5000/api/ai/generate_description
Content-Type: application/json

{
    "location_id": 1,
    "style": "详细",
    "focus": "历史"
}
```

### 4. 生成旅游建议

```
POST http://localhost:5000/api/ai/generate_tips
Content-Type: application/json

{
    "location_ids": [1, 3],
    "season": "春季",
    "preferences": ["文化", "美食"],
    "budget": "经济"
}
```

## 注意事项

1. AI 生成的内容仅供参考，实际旅游计划应根据个人情况和最新信息进行调整。
2. 生成的内容质量依赖于系统知识库的丰富程度，对于冷门地点可能信息较少。
3. 文章摘要功能需要原文内容质量较高，否则生成的摘要可能不够准确或连贯。
4. 旅游建议会根据季节变化，同一地点在不同季节的建议可能有很大差异。
5. 系统会定期更新知识库，以提供最新的地点信息和旅游建议。