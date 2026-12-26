@echo off
setlocal enabledelayedexpansion

title Vijayraj Gems ^& Jewellery Shop Management System
cd /d "%~dp0"

echo ==================================================================
echo   Starting Vijayraj Gems ^& Jewellery Shop Management System
echo ==================================================================

REM 1. Start MySQL 8.4 and prepare the database
set "MYSQL_HOME=C:\Program Files\MySQL\MySQL Server 8.4"
subst V: "%MYSQL_HOME%" >nul 2>&1
set "MYSQL_BIN=V:\bin"
set "MYSQLD=%MYSQL_BIN%\mysqld.exe"
set "MYSQL=%MYSQL_BIN%\mysql.exe"
set "MYSQLADMIN=%MYSQL_BIN%\mysqladmin.exe"
set "MYSQL_DATA=C:\VijayrajApp\mysql84-data"

"%MYSQLADMIN%" -u root ping >nul 2>&1
if !errorlevel! neq 0 (
    if exist "%MYSQLD%" (
        if not exist "%MYSQL_DATA%\mysql" (
            echo [INFO] Initializing the local MySQL database...
            if not exist "%MYSQL_DATA%" mkdir "%MYSQL_DATA%"
            "%MYSQLD%" --initialize-insecure --datadir="%MYSQL_DATA%" --console >nul 2>&1
            if !errorlevel! neq 0 (
                echo [ERROR] Could not initialize MySQL.
                pause
                exit /b 1
            )
        )

        echo [INFO] Starting MySQL...
        start "" /b "%MYSQLD%" "--datadir=%MYSQL_DATA%" "--port=3306" "--bind-address=127.0.0.1" "--console"
        set MYSQL_READY=0
        for /l %%N in (1,1,20) do (
            if !MYSQL_READY! equ 0 (
                "%MYSQLADMIN%" -u root ping >nul 2>&1
                if !errorlevel! equ 0 set MYSQL_READY=1
                if !MYSQL_READY! equ 0 timeout /t 1 /nobreak >nul
            )
        )

        if !MYSQL_READY! equ 0 (
            echo [ERROR] MySQL did not start. Check MySQL's console output.
            pause
            exit /b 1
        )
    ) else (
        echo [ERROR] MySQL 8.4 was not found at "%MYSQL_HOME%"
        pause
        exit /b 1
    )
)

"%MYSQL%" -u root -e "CREATE DATABASE IF NOT EXISTS vijayraj_jewellery CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;" >nul 2>&1
set "SETUP_MARKER=C:\VijayrajApp\database-ready.marker"
if not exist "%SETUP_MARKER%" (
    echo [INFO] Applying database updates...
    "%MYSQL%" -u root --silent --batch vijayraj_jewellery -e "SOURCE sql/migration_ecommerce.sql"
    if !errorlevel! neq 0 (
        echo [ERROR] Database migration failed.
        pause
        exit /b 1
    )
    "%MYSQL%" -u root --silent --batch vijayraj_jewellery -e "SOURCE sql/seed_ecommerce.sql"
    if !errorlevel! neq 0 (
        echo [ERROR] Database seed failed.
        pause
        exit /b 1
    )
    type nul > "%SETUP_MARKER%"
)
echo [OK] MySQL is active on port 3306.

REM 2. Check the virtual environment
if not exist "venv\Scripts\python.exe" (
    echo [ERROR] Virtual environment not found in venv\
    pause
    exit /b 1
)

REM 3. Set Python UTF-8 encoding and start the app
set PYTHONUTF8=1
echo.
echo ==================================================================
echo   Application is starting!
echo   URL:              http://127.0.0.1:5001
echo.
echo   Admin: admin / Admin@123
echo ==================================================================
echo Press Ctrl+C to stop the application.
echo.

call ".\venv\Scripts\python.exe" run.py
