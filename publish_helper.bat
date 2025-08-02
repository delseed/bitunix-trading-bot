@echo off
echo ========================================
echo    🚀 GitHub Upload Helper
echo ========================================
echo.

set /p username="Enter your GitHub username: "

echo.
echo Creating repository URL...
set repo_url=https://github.com/%username%/bitunix-trading-bot.git

echo.
echo ========================================
echo   📋 Instructions:
echo ========================================
echo.
echo 1. Go to: https://github.com/new
echo 2. Repository name: bitunix-trading-bot
echo 3. Description: Professional cryptocurrency futures trading bot for Bitunix exchange
echo 4. Make it Public or Private (your choice)
echo 5. DON'T check README, .gitignore, or license (we have them)
echo 6. Click "Create repository"
echo.
echo ========================================
echo   🔗 Then run these commands:
echo ========================================
echo.
echo git remote add origin %repo_url%
echo git push -u origin main
echo.
echo ========================================
echo   🌐 Your project will be available at:
echo ========================================
echo.
echo %repo_url%
echo.
echo ========================================
echo   📝 Final steps:
echo ========================================
echo.
echo 1. Rename README_GITHUB.md to README.md
echo 2. Replace 'yourusername' with '%username%' in README
echo.
pause
