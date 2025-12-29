@echo off
REM 🚀 АВТОМАТИЧНИЙ СКРИПТ ПІДГОТОВКИ (для Windows)
REM Збережіть як setup_windows.bat і запустіть від адміністратора

echo.
echo 🚀 АВТОМАТИЧНА ПІДГОТОВКА AutoNegativeTool
echo ============================================
echo.

REM Перехід до папки проекту
cd /d "C:\Users\user\Documents\TechQC projects\AutoNegativeToolProd" || exit /b 1

echo ✅ Папка коректна
echo.

REM Встановлення залежностей
echo 📦 Встановлення бібліотек (1 із 2)...
pip install -r requirements.txt

if %ERRORLEVEL% EQU 0 (
    echo ✅ playwright і pyinstaller встановлені
) else (
    echo ❌ Помилка при встановленні
    echo Спробуйте запустити PowerShell від адміністратора
    pause
    exit /b 1
)

REM Встановлення Chromium
echo.
echo 🌐 Встановлення Chromium (2 із 2)...
python -m playwright install chromium

if %ERRORLEVEL% EQU 0 (
    echo ✅ Chromium встановлений
) else (
    echo ❌ Помилка при встановленні Chromium
    pause
    exit /b 1
)

echo.
echo ============================================
echo 🎉 ПІДГОТОВКА ЗАВЕРШЕНА!
echo ============================================
echo.
echo Теперь ви можете:
echo 1. Тестувати програму:
echo    python src/main.py
echo.
echo 2. Створити .exe (для Windows):
echo    python build.py --platform windows
echo.
echo 3. Створити .exe (на Mac-машині):
echo    python build.py --platform windows
echo.
pause
