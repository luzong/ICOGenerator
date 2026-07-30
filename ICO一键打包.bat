@echo off
chcp 65001 >nul
title ICO图标生成器 - 打包脚本

echo ============================================
echo    ICO图标生成器 - 打包脚本
echo ============================================
echo.

echo [检查Python]
python --version
if %errorlevel% neq 0 (
    echo [错误] 未找到Python，请先安装Python
    pause
    exit
)
echo.

echo [安装依赖]
pip install pyinstaller pillow tkinterdnd2
echo.

echo [清理旧文件]
if exist build rd /s /q build
if exist dist rd /s /q dist
echo.

echo [开始打包]
echo.

pyinstaller --onefile --windowed --name="ICOGenerator" --add-data="ico_img.png;." --add-data="ico_ico.png;." --add-data="ico_ico.ico;." --hidden-import="PIL" --hidden-import="tkinterdnd2" --hidden-import="PIL._tkinter_finder" --collect-data="tkinterdnd2" --icon="ico_ico.ico" --clean ICOGenerator.py

echo.
if exist "dist\ICOGenerator.exe" (
    echo ============================================
    echo    打包成功！
    echo ============================================
    echo.
    echo 输出: dist\ICOGenerator.exe
    echo.
    start dist
) else (
    echo ============================================
    echo    打包失败，请检查错误信息
    echo ============================================
)

echo.
pause