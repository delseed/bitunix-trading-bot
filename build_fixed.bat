@echo off
echo ══════════════════════════════════════════════
echo    CryptoScalper AI - Fixed Build Script
echo ══════════════════════════════════════════════
echo.

REM Clean previous builds
echo Cleaning previous builds...
if exist "build" rmdir /s /q "build"
if exist "dist" rmdir /s /q "dist"
if exist "*.spec" del "*.spec"

REM Install/upgrade PyInstaller
echo Installing PyInstaller...
pip install --upgrade pyinstaller

echo.
echo Building executable (without UPX compression)...
echo.

REM Simple build without UPX to avoid DLL issues
pyinstaller --onefile --noconsole --name "CryptoScalper-AI" ^
    --add-data "config.py;." ^
    --add-data ".env.example;." ^
    --add-data "src;src" ^
    --hidden-import=tkinter ^
    --hidden-import=tkinter.ttk ^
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
    echo Testing the executable...
    "dist\CryptoScalper-AI.exe" --help >nul 2>&1
    if errorlevel 1 (
        echo ⚠️  Executable built but may have runtime issues
    ) else (
        echo ✅ Executable tested and working
    )
    echo.
    echo Location: dist\CryptoScalper-AI.exe
) else (
    echo ❌ Build failed!
)

pause
