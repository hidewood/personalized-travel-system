@echo off
echo 正在设置数据库...

REM 设置MySQL连接参数
set MYSQL_USER=root
set MYSQL_PASSWORD=hide
set MYSQL_HOST=localhost
set MYSQL_DB=study_tour_system

REM 创建数据库（如果不存在）
echo 创建数据库（如果不存在）...
mysql -u%MYSQL_USER% -p%MYSQL_PASSWORD% -e "CREATE DATABASE IF NOT EXISTS %MYSQL_DB% DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;"

REM 执行SQL文件
echo 执行SQL文件...
mysql -u%MYSQL_USER% -p%MYSQL_PASSWORD% %MYSQL_DB% < ..\src\main\resources\database\study_tour_system.sql

REM 运行Python脚本更新地点数据
echo 运行Python脚本更新地点数据...
python update_locations.py

echo 数据库设置完成！
pause
