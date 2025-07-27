@echo off
echo =======================================
echo    Bitunix Trading Bot - Final Test
echo =======================================
echo.

echo [1] Testing Network Connection...
python network_test.py
echo.
echo Press any key to continue with API test...
pause >nul

echo.
echo [2] Testing Bitunix API...
python bitunix_final_test.py
echo.

echo =======================================
echo           Test Complete
echo =======================================
pause
