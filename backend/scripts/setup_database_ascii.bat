@echo off
echo Setting up database...

REM MySQL connection parameters
set MYSQL_USER=root
set MYSQL_PASSWORD=hide
set MYSQL_HOST=localhost
set MYSQL_DB=study_tour_system

REM Create database if not exists
echo Creating database if not exists...
mysql -u%MYSQL_USER% -p%MYSQL_PASSWORD% -e "CREATE DATABASE IF NOT EXISTS %MYSQL_DB% DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;"

REM Execute SQL file
echo Executing SQL file...
mysql -u%MYSQL_USER% -p%MYSQL_PASSWORD% %MYSQL_DB% < ..\src\main\resources\database\study_tour_system.sql

REM Run Python script to update location data
echo Running Python script to update location data...
python update_locations.py

echo Database setup complete!
pause
