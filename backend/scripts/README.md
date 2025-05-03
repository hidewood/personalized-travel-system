# 数据库迁移指南

本指南将帮助您将Java版本的数据库迁移到Flask版本的数据库。

## 前提条件

1. 确保您已经安装了Python 3.10或更高版本
2. 确保您已经安装了MySQL数据库
3. 确保Java版本的数据库已经创建并包含数据
4. 确保您已经安装了所有必要的Python依赖项（可以通过运行`pip install -r requirements.txt`来安装）

## 配置

在运行迁移脚本之前，您需要配置数据库连接信息。您可以通过创建一个`.env`文件或设置环境变量来实现。

### 创建`.env`文件

在`backend`目录下创建一个`.env`文件，包含以下内容：

```
# Java数据库配置
JAVA_DB_HOST=localhost
JAVA_DB_USER=root
JAVA_DB_PASSWORD=123456
JAVA_DB_NAME=study_tour_system

# Flask数据库配置
FLASK_DB_HOST=localhost
FLASK_DB_USER=root
FLASK_DB_PASSWORD=123456
FLASK_DB_NAME=travel_system
```

请根据您的实际情况修改这些值。

## 运行迁移脚本

1. 确保您的虚拟环境已经激活：
   ```
   # Windows
   venv\Scripts\activate
   
   # macOS/Linux
   source venv/bin/activate
   ```

2. 运行迁移脚本：
   ```
   cd backend
   python scripts/db_migration.py
   ```

3. 脚本将执行以下操作：
   - 创建Flask数据库（如果不存在）
   - 创建所有必要的表
   - 从Java数据库迁移locations数据
   - 从Java数据库迁移vertices数据
   - 从Java数据库迁移edges数据
   - 从Java数据库迁移users数据

## 注意事项

1. 迁移脚本会清空目标数据库中的现有数据。如果您已经在Flask数据库中有重要数据，请先备份。

2. 脚本会自动为Java数据库中的用户生成电子邮件地址和密码哈希。用户的电子邮件地址将是`username@example.com`，密码将保持不变。

3. 如果您遇到任何问题，请检查错误消息并确保您的数据库配置正确。

4. 如果您需要只迁移特定的表，可以修改`main`函数中的调用顺序或注释掉不需要的迁移函数。

## 手动迁移

如果自动迁移脚本不能满足您的需求，您也可以手动迁移数据：

1. 从Java数据库导出数据：
   ```
   mysqldump -u root -p study_tour_system > java_data.sql
   ```

2. 修改SQL文件以适应Flask数据库的表结构

3. 将修改后的SQL导入Flask数据库：
   ```
   mysql -u root -p travel_system < modified_data.sql
   ```

## 故障排除

如果您遇到以下问题，请尝试以下解决方案：

1. **连接错误**：确保MySQL服务正在运行，并且您提供的用户名和密码正确。

2. **表不存在**：确保您已经运行了Flask应用程序至少一次，以创建所有必要的表。

3. **数据类型错误**：检查Java和Flask数据库之间的数据类型差异，并在必要时修改迁移脚本。
