@echo off
echo ========================================
echo    🚀 Replit Upload Helper
echo ========================================
echo.
echo This guide helps you upload your Bitunix Trading Bot to Replit
echo.
echo ========================================
echo   📋 Step-by-Step Instructions:
echo ========================================
echo.
echo 1. Go to: https://replit.com
echo 2. Click "Create Repl"
echo 3. Select "Python" template
echo 4. Name: bitunix-trading-bot
echo 5. Click "Create Repl"
echo.
echo 6. Upload these files to your Replit:
echo    ✅ main_replit.py
echo    ✅ config.py
echo    ✅ requirements_replit.txt
echo    ✅ replit_setup.py
echo    ✅ src/ folder (complete)
echo.
echo 7. In Replit Shell, run:
echo    pip install -r requirements_replit.txt
echo.
echo 8. Add to Replit Secrets:
echo    Key: BITUNIX_API_KEY
echo    Value: 63b58d63812da6bc2a194b3269da2795
echo    
echo    Key: BITUNIX_SECRET_KEY
echo    Value: 365a46e499722b2e92df829e795f61aa
echo.
echo 9. Run the bot:
echo    python main_replit.py
echo.
echo ========================================
echo   🌐 Access your bot at:
echo ========================================
echo.
echo https://your-repl-name.username.repl.co
echo.
echo ========================================
echo   ✅ Files ready for upload:
echo ========================================
echo.
dir /b main_replit.py 2>nul && echo ✅ main_replit.py || echo ❌ main_replit.py missing
dir /b config.py 2>nul && echo ✅ config.py || echo ❌ config.py missing
dir /b requirements_replit.txt 2>nul && echo ✅ requirements_replit.txt || echo ❌ requirements_replit.txt missing
dir /b replit_setup.py 2>nul && echo ✅ replit_setup.py || echo ❌ replit_setup.py missing
dir /b src 2>nul && echo ✅ src/ folder || echo ❌ src/ folder missing
echo.
echo ========================================
echo   🎉 Ready for Replit!
echo ========================================
echo.
pause
