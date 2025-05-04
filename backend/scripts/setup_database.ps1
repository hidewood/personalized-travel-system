# 设置数据库脚本

Write-Host "Setting up database..." -ForegroundColor Green

# MySQL连接参数
$MYSQL_USER = "root"
$MYSQL_PASSWORD = "hide"
$MYSQL_HOST = "localhost"
$MYSQL_DB = "study_tour_system"

# 创建数据库（如果不存在）
Write-Host "Creating database if not exists..." -ForegroundColor Yellow
$createDbCmd = "mysql -u$MYSQL_USER -p$MYSQL_PASSWORD -e ""CREATE DATABASE IF NOT EXISTS $MYSQL_DB DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;"""
Invoke-Expression $createDbCmd

# 执行SQL文件
Write-Host "Executing SQL file..." -ForegroundColor Yellow
$sqlFilePath = "..\src\main\resources\database\study_tour_system.sql"
$executeSqlCmd = "mysql -u$MYSQL_USER -p$MYSQL_PASSWORD $MYSQL_DB < ""$sqlFilePath"""
Invoke-Expression $executeSqlCmd

# 安装Python依赖
Write-Host "Installing Python dependencies..." -ForegroundColor Yellow
pip install -r requirements.txt

# 运行Python脚本更新地点数据
Write-Host "Running Python script to update location data..." -ForegroundColor Yellow
python update_locations.py

Write-Host "Database setup complete!" -ForegroundColor Green
Write-Host "Press any key to continue..."
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
