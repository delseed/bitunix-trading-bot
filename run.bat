@echo off
echo ══════════════════════════════════════════════
echo       CryptoScalper AI - Quick Start
echo ══════════════════════════════════════════════
echo.

REM Check if .env file exists
if not exist ".env" (
    echo ⚠️  .env file not found!
    echo.
    echo Creating .env from template...
    copy ".env.example" ".env" >nul
    echo ✓ .env file created
    echo.
    echo ❗ IMPORTANT: Edit .env file and add your Bitunix API credentials
    echo    before running the bot!
    echo.
    echo Opening .env file for editing...
    notepad .env
    echo.
    echo Press any key after saving your API credentials...
    pause >nul
)

REM Check if executable exists
if exist "dist\CryptoScalper-AI.exe" (
    echo ✓ Executable found
    echo.
    echo Starting CryptoScalper AI...
    echo.
    start "" "dist\CryptoScalper-AI.exe"
) else if exist "CryptoScalper-AI.exe" (
    echo ✓ Executable found
    echo.
    echo Starting CryptoScalper AI...
    echo.
    start "" "CryptoScalper-AI.exe"
) else (
    echo ❌ Executable not found!
    echo.
    echo Please run build.bat first to create the executable
    echo or download the pre-built version.
    echo.
    pause
)

echo.
echo Bot started successfully!
echo Check the GUI window for trading status.
echo.
pause
