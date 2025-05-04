# 地点数据设置指南

## 修改内容

我们已经对SQL文件和相关脚本进行了以下修改：

1. **修改locations表的image_url格式**：
   - 每个地点的图片URL格式为：`/uploads/locations/{location_id}_{name}.jpg`
   - 例如：`/uploads/locations/1_清华大学.jpg`

2. **为每个地点添加描述**：
   - 每个地点都有一个30字以内的描述
   - 描述内容根据地点类型和特点生成

3. **创建图片生成脚本**：
   - 自动为每个地点生成对应的图片
   - 图片包含地点名称和ID
   - 教育类地点使用蓝色背景，景点类地点使用绿色背景

## 使用方法

### 安装依赖

首先，安装所需的Python依赖：

```bash
pip install pymysql python-dotenv pillow
```

### 设置数据库并生成图片

运行以下脚本，将自动设置数据库并为每个地点生成图片：

```bash
python setup_database_with_images.py
```

这个脚本会：
1. 创建数据库（如果不存在）
2. 执行SQL文件，创建表结构和插入数据
3. 为每个地点生成对应的图片

### 仅生成图片

如果您只想生成图片，可以运行：

```bash
python generate_location_images.py
```

## 图片存储位置

所有图片将保存在以下目录：

```
C:\4th_semester\data_structure\personalized-travel-system\backend\uploads\locations
```

## 注意事项

1. 确保MySQL服务已启动。

2. 如果您的MySQL用户名和密码不是root/hide，请修改脚本中的数据库配置。

3. 如果您想使用自己的图片，可以将图片放置在上述目录中，并按照`{location_id}_{name}.jpg`的格式命名。

4. 如果您需要修改地点描述，可以直接编辑SQL文件中的INSERT语句或UPDATE语句。

## 数据库结构

locations表的结构如下：

```sql
CREATE TABLE `locations` (
  `location_id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(255) DEFAULT NULL,
  `type` int DEFAULT NULL,
  `keyword` varchar(255) DEFAULT NULL,
  `popularity` int DEFAULT NULL,
  `evaluation` int DEFAULT NULL,
  `image_url` varchar(255) DEFAULT '/uploads/locations/default_location.jpg',
  `description` text,
  PRIMARY KEY (`location_id`)
) ENGINE=InnoDB AUTO_INCREMENT=202 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
```

其中：
- `type=0` 表示教育类地点
- `type=1` 表示景点类地点
- `image_url` 存储图片的URL路径
- `description` 存储地点的描述文本
