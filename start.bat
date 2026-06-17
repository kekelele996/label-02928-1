@echo off
chcp 65001 >nul
echo ========================================
echo    小恐龙游戏 - 启动脚本 (Windows)
echo ========================================
echo.

:: 检查 Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [错误] 未找到 Python，请先安装 Python 3.8+
    echo 下载地址: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo [1/3] 检测到 Python:
python --version

:: 安装依赖
echo.
echo [2/3] 安装 Python 依赖...

:: 使用 pygame-ce（社区版），对新版 Python 兼容性更好
pip install pygame-ce -q
if errorlevel 1 (
    echo [错误] pygame-ce 安装失败
    pause
    exit /b 1
)
echo 依赖安装完成

:: 启动游戏
echo.
echo [3/3] 启动游戏...
echo.
python backend\main.py

pause
