@echo off
echo ══════════════════════════════════════════════
echo     CryptoScalper AI - Direct Python Run
echo ══════════════════════════════════════════════
echo.

REM Check Python
python --version
if errorlevel 1 (
    echo ❌ Python not found!
    pause
    exit /b 1
)

REM Check/create .env
if not exist ".env" (
    echo Creating .env file...
    copy ".env.example" ".env"
    echo.
    echo ⚠️  Please edit .env file with your Bitunix API credentials
    echo    Opening .env for editing...
    notepad .env
    echo.
    echo Press any key after saving your API keys...
    pause >nul
)

REM Install dependencies
echo Installing dependencies...
pip install -r requirements.txt

echo.
echo ✅ Starting CryptoScalper AI...
echo.

REM Run directly with Python
python main.py

pause
