# Database Setup Guide

## Problem Description

When running the SQL file, you encountered an error:
```
-- ----------------------------
-- Table structure for article_scores
-- ----------------------------
1046 - No database selected
```

This error indicates that no database was selected when executing the SQL script.

## Solution

We've created several scripts to help you set up the database and update location data with default images and descriptions.

## Usage Instructions

### Method 1: Using Python Script (Recommended)

1. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

2. Run the Python setup script:
   ```
   python setup_database.py
   ```

   This script will:
   - Create the database if it doesn't exist
   - Execute the SQL file
   - Create a default image if it doesn't exist
   - Update location data with default images and descriptions

### Method 2: Using PowerShell Script

1. Run the PowerShell script:
   ```
   .\setup_database.ps1
   ```

   Note: You may need to set the execution policy to allow running scripts:
   ```
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   ```

### Method 3: Manual Setup

1. Create the database:
   ```sql
   CREATE DATABASE IF NOT EXISTS study_tour_system DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;
   ```

2. Execute the SQL file:
   ```
   mysql -uroot -phide study_tour_system < ..\src\main\resources\database\study_tour_system.sql
   ```

3. Run the Python script to update location data:
   ```
   python update_locations.py
   ```

## Default Image

The default image path is: `C:\4th_semester\data_structure\personalized-travel-system\backend\uploads\locations\default_location.jpg`

If this path doesn't exist, the update script will automatically create a simple default image.

## Notes

1. Make sure MySQL service is running.

2. If your MySQL username and password are not root/hide, please modify the database configuration in the scripts.

3. If you want to use your own default image, place it at `C:\4th_semester\data_structure\personalized-travel-system\backend\uploads\locations\default_location.jpg`.

4. If you need to set different default descriptions for different types of locations, you can modify the `LOCATION_DESCRIPTIONS` dictionary in the `update_locations.py` script.
