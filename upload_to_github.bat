@echo off
echo ===============================================
echo    GitHub Upload Helper - کمکی آپلود گیت‌هاب
echo ===============================================
echo.
echo 📋 مراحل آپلود:
echo.
echo 1. در GitHub.com یک repository جدید بسازید:
echo    نام: bitunix-trading-bot
echo.
echo 2. نام کاربری GitHub خود را وارد کنید:
set /p username="GitHub Username: "
echo.
echo 3. دستورات زیر اجرا می‌شود:
echo.
echo git remote add origin https://github.com/%username%/bitunix-trading-bot.git
echo git push -u origin main
echo.
pause
echo.
echo 🚀 در حال اتصال به GitHub...
git remote add origin https://github.com/%username%/bitunix-trading-bot.git
echo.
echo 📤 در حال آپلود فایل‌ها...
git push -u origin main
echo.
if %errorlevel% == 0 (
    echo ✅ آپلود موفقیت‌آمیز!
    echo 🌐 پروژه شما در آدرس زیر قابل دسترس است:
    echo https://github.com/%username%/bitunix-trading-bot
    echo.
    echo 📝 مراحل بعدی:
    echo 1. README_GITHUB.md را به README.md تغییر نام دهید
    echo 2. در README فایل USERNAME را با %username% جایگزین کنید
    echo 3. Screenshots اضافه کنید اگر خواستید
) else (
    echo ❌ خطا در آپلود!
    echo 💡 ابتدا repository را در GitHub بسازید
    echo 💡 یا نام کاربری را درست وارد کنید
)
echo.
pause
