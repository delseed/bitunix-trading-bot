@echo off
echo ══════════════════════════════════════════════
echo    CryptoScalper AI - Windows Build Script
echo ══════════════════════════════════════════════
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python not found! Please install Python 3.13+
    pause
    exit /b 1
)

echo ✓ Python found
echo.

REM Install PyInstaller if not already installed
echo Installing PyInstaller...
pip install pyinstaller

echo.
echo Building standalone executable...
echo.

REM Create optimized standalone executable
pyinstaller --onefile --windowed --name "CryptoScalper-AI" ^
    --icon=icon.ico ^
    --add-data "config.py;." ^
    --add-data ".env.example;." ^
    --hidden-import=tkinter ^
    --hidden-import=websockets ^
    --hidden-import=requests ^
    --hidden-import=pandas ^
    --hidden-import=numpy ^
    --hidden-import=cryptography ^
    --clean main.py

echo.
if exist "dist\CryptoScalper-AI.exe" (
    echo ✅ Build successful!
    echo.
    echo Executable location: dist\CryptoScalper-AI.exe
    echo Size: 
    dir "dist\CryptoScalper-AI.exe" | findstr "CryptoScalper-AI.exe"
    echo.
    echo ℹ️  Don't forget to create a .env file with your API keys
    echo    before running the executable.
) else (
    echo ❌ Build failed!
)

echo.
pause
