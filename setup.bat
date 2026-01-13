@echo off
chcp 65001 >nul
echo ========================================
echo 番茄小说发布工具 - 环境安装脚本
echo ========================================
echo.

echo [1/4] 创建虚拟环境...
python -m venv venv
if %errorlevel% neq 0 (
    echo ❌ 创建虚拟环境失败，请检查 Python 是否正确安装
    pause
    exit /b 1
)
echo ✅ 虚拟环境创建成功
echo.

echo [2/4] 激活虚拟环境...
call venv\Scripts\activate.bat
echo ✅ 虚拟环境已激活
echo.

echo [3/4] 安装 Python 依赖...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ❌ 依赖安装失败
    pause
    exit /b 1
)
echo ✅ Python 依赖安装成功
echo.

echo [4/4] 安装 Playwright 浏览器...
playwright install chromium
if %errorlevel% neq 0 (
    echo ❌ Playwright 浏览器安装失败
    pause
    exit /b 1
)
echo ✅ Playwright 浏览器安装成功
echo.

echo ========================================
echo 🎉 安装完成！
echo ========================================
echo.
echo 使用方法：
echo   1. 双击运行 start.bat 启动程序
echo   2. 或者手动运行：
echo      venv\Scripts\activate
echo      streamlit run app.py
echo.
pause
