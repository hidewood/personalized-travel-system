# 使用Deepseek API更新地点数据

本文档说明如何使用Deepseek API更新locations表中的image_url和description，并生成对应的图片。

## 功能说明

1. **更新image_url**：
   - 将每个地点的图片URL格式化为：`/uploads/locations/{location_id}_{name}.jpg`
   - 例如：`/uploads/locations/1_清华大学.jpg`

2. **生成description**：
   - 使用Deepseek API为每个地点生成30字以内的描述
   - 如果API调用失败，将使用备用描述

3. **生成图片**：
   - 为每个地点生成对应的图片
   - 教育类地点使用蓝色背景，景点类地点使用绿色背景
   - 图片包含地点名称和ID

## 准备工作

1. **安装依赖**：
   ```bash
   pip install pymysql python-dotenv pillow requests
   ```

2. **配置Deepseek API密钥**：
   - 在`.env`文件中设置`DEEPSEEK_API_KEY`
   - 如果没有Deepseek API密钥，脚本将使用备用描述

## 使用方法

### 方法一：一键更新（推荐）

运行主脚本，自动完成所有更新：

```bash
python update_locations_main.py
```

这将：
1. 更新SQL文件中的所有locations记录
2. 为每个地点生成图片

### 方法二：分步更新

1. **仅更新SQL文件**：
   ```bash
   python update_locations_with_deepseek.py
   ```

2. **仅生成图片**：
   ```bash
   python generate_location_images.py
   ```

## 文件说明

- `update_locations_with_deepseek.py`：使用Deepseek API更新SQL文件中的locations记录
- `generate_location_images.py`：为每个地点生成图片
- `update_locations_main.py`：主脚本，调用上述两个脚本完成所有更新

## 注意事项

1. **Deepseek API密钥**：
   - 如果没有设置`DEEPSEEK_API_KEY`，脚本将使用备用描述
   - 备用描述根据地点类型和关键词生成，可能不如API生成的描述准确

2. **图片存储位置**：
   - 所有图片将保存在`backend/uploads/locations`目录中
   - 确保该目录存在并有写入权限

3. **数据库连接**：
   - 脚本使用`.env`文件中的数据库配置
   - 确保数据库配置正确，并且数据库服务已启动

4. **SQL文件路径**：
   - 脚本假设SQL文件位于`src/main/resources/database/study_tour_system.sql`
   - 如果SQL文件位置不同，请修改脚本中的`SQL_FILE_PATH`变量

## 故障排除

1. **API调用失败**：
   - 检查`DEEPSEEK_API_KEY`是否正确
   - 检查网络连接是否正常
   - 如果API调用失败，脚本将使用备用描述

2. **图片生成失败**：
   - 检查`PIL`库是否正确安装
   - 检查图片目录是否有写入权限
   - 检查是否有足够的磁盘空间

3. **数据库连接失败**：
   - 检查数据库配置是否正确
   - 检查数据库服务是否启动
   - 如果数据库连接失败，脚本将尝试从SQL文件生成图片
