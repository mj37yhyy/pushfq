@echo off
chcp 65001 >nul
echo ========================================
echo 番茄小说发布工具 - 启动中...
echo ========================================
echo.

if not exist venv (
    echo ❌ 虚拟环境不存在，请先运行 setup.bat 安装环境
    pause
    exit /b 1
)

echo 激活虚拟环境...
call venv\Scripts\activate.bat

echo 启动程序...
echo.
echo 📢 程序启动后会自动打开浏览器
echo 📢 关闭此窗口将停止程序
echo.
streamlit run app.py

pause
