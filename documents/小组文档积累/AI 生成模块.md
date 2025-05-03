# AI 生成模块 API 文档

本文档详细描述了 Flask 版本后端的 AI 生成模块 API 接口及其在 Postman 中的测试用例。

## 目录

1. [生成旅游计划](#生成旅游计划)
2. [生成文章摘要](#生成文章摘要)
3. [生成地点描述](#生成地点描述)
4. [生成旅游建议](#生成旅游建议)
5. [生成场景描述](#生成场景描述)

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

## 生成场景描述

### 接口信息

- **URL**: `/api/ai/generate`
- **方法**: `POST`
- **描述**: 根据提供的场景描述生成详细的视觉描述，可用于图像或动画生成
- **请求体**: JSON

### 请求参数

| 参数名 | 类型   | 必填 | 描述                       |
| ------ | ------ | ---- | -------------------------- |
| prompt | string | 是   | 场景描述，如"北京长城日落" |

### 响应

#### 成功响应 (200 OK)

```json
{
    "status": "generated",
    "description": "这是一幅壮丽的北京长城日落场景。夕阳西下，金色的阳光洒在蜿蜒于山脊的长城上，将其染成了橙红色。长城的砖石结构清晰可见，显示出其古老而坚固的特性。远处的山峦层层叠叠，在夕阳的映照下呈现出紫蓝色的剪影。天空被染成了橙红色、粉色和紫色的渐变，几朵薄云点缀其中，增添了画面的层次感。整个场景色彩温暖而丰富，营造出一种宁静而壮观的氛围，完美捕捉了中国这一标志性文化遗产的宏伟与历史感。",
    "url": "/generated/scene_20250503_123456.txt"
}
```

#### 错误响应

- **参数缺失** (400 Bad Request)

```json
{
    "status": "error",
    "message": "Missing required parameters",
    "error": "No prompt provided"
}
```

### Postman 测试

1. 打开 Postman
2. 创建新请求
3. 设置请求方法为 `POST`
4. 输入 URL: `http://localhost:5000/api/ai/generate`
5. 选择 Body 选项卡，选择 raw，设置类型为 JSON
6. 输入请求体:

```json
{
    "prompt": "北京长城日落"
}
```

7. 点击 Send 按钮发送请求

## AI 生成技术说明

AI 生成模块使用以下技术和方法：

### 1. 大模型 API 调用

系统通过调用 DeepSeek API 实现 AI 生成功能。DeepSeek 是一个强大的大语言模型，能够根据提示词生成高质量的文本内容。系统使用 `deepseek-chat` 模型，该模型经过了大量文本数据的训练，具有强大的自然语言理解和生成能力。

### 2. 提示词工程

系统为每个生成任务设计了详细的提示词模板，通过精心设计的提示词引导 AI 模型生成符合要求的内容。提示词包含任务描述、输入数据、输出格式要求等信息，确保生成的内容结构化且符合预期。

### 3. 本地回退机制

系统实现了完善的本地回退机制，当 AI API 调用失败时，会自动切换到本地生成方案：

- **模板生成**：对于结构化的内容（如旅游计划），系统使用预定义的模板，结合地点信息和用户偏好，生成个性化的内容。
- **抽取式摘要**：从原文中选择最重要的句子组成摘要。
- **规则引擎**：根据目的地、季节、用户偏好和预算等因素，应用一系列预定义的规则，生成相应的建议。

### 4. 缓存机制

系统实现了 AI 响应缓存机制，相同的请求会直接从缓存中获取结果，减少 API 调用次数，提高响应速度，降低成本。缓存有过期时间设置，确保数据的时效性。

### 5. JSON 处理

系统能够处理 AI 返回的 JSON 格式数据，包括解析、验证和错误处理。对于非标准 JSON 响应，系统会尝试提取有效的 JSON 部分，确保数据的可用性。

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

### 5. 生成场景描述

```
POST http://localhost:5000/api/ai/generate
Content-Type: application/json

{
    "prompt": "北京长城日落"
}
```

## 注意事项

1. AI 生成的内容仅供参考，实际旅游计划应根据个人情况和最新信息进行调整。
2. 生成内容的质量依赖于 DeepSeek API 的响应质量，可能会因为网络问题或 API 限制而降低。
3. 系统实现了本地回退机制，即使 AI API 调用失败，也能提供基本的生成功能。
4. 文章摘要功能需要原文内容质量较高，否则生成的摘要可能不够准确或连贯。
5. 旅游建议会根据季节变化，同一地点在不同季节的建议可能有很大差异。
6. API 调用可能会产生费用，系统通过缓存机制减少重复调用，降低成本。
7. 生成的场景描述仅提供文本描述，不会生成实际的图像或动画。