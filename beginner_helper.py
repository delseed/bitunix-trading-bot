#!/usr/bin/env python3
"""
اسکریپت کمکی برای مبتدیان
Helper script for beginners
"""

def print_welcome():
    print("🤖 خوش آمدید به ربات معاملاتی Bitunix!")
    print("=" * 50)
    print()

def print_replit_steps():
    print("📋 مراحل بارگزاری در Replit:")
    print()
    
    steps = [
        "🌐 1. به replit.com بروید",
        "➕ 2. Create Repl کلیک کنید", 
        "🐍 3. Python template انتخاب کنید",
        "📝 4. نام: bitunix-trading-bot",
        "📁 5. فایل‌ها را آپلود کنید",
        "📦 6. pip install -r requirements_replit.txt",
        "🔐 7. کلیدهای API در Secrets",
        "▶️ 8. python main_replit.py",
        "🌐 9. آدرس وب را باز کنید",
        "🎉 10. از ربات استفاده کنید!"
    ]
    
    for step in steps:
        print(step)
        print()

def print_files_needed():
    print("📂 فایل‌های مورد نیاز:")
    print()
    
    files = [
        "✅ main_replit.py (اصلی)",
        "✅ config.py (تنظیمات)", 
        "✅ requirements_replit.txt (کتابخانه‌ها)",
        "✅ replit_setup.py (راه‌اندازی)",
        "📁 src/ (کل پوشه)",
        "   ├── api/bitunix_client.py",
        "   ├── gui/main_window.py", 
        "   ├── indicators/technical_analysis.py",
        "   └── strategy/trading_strategy.py"
    ]
    
    for file in files:
        print(file)
    print()

def print_api_keys():
    print("🔑 کلیدهای API شما:")
    print()
    print("Key 1: BITUNIX_API_KEY")
    print("Value: 63b58d63812da6bc2a194b3269da2795")
    print()
    print("Key 2: BITUNIX_SECRET_KEY") 
    print("Value: 365a46e499722b2e92df829e795f61aa")
    print()

def print_troubleshooting():
    print("🔧 عیب‌یابی مشکلات رایج:")
    print()
    
    problems = [
        "❌ خطای Module not found:",
        "   💡 pip install -r requirements_replit.txt",
        "",
        "❌ API keys not found:",
        "   💡 بررسی کنید Secrets درست اضافه شده باشد",
        "",
        "❌ صفحه باز نمی‌شود:",
        "   💡 چند دقیقه صبر کنید و دوباره امتحان کنید",
        "",
        "❌ Connection failed:",
        "   💡 نگران نباشید، در حالت Simulation کار می‌کند"
    ]
    
    for problem in problems:
        print(problem)
    print()

def print_benefits():
    print("🌟 مزایای Replit:")
    print()
    
    benefits = [
        "✅ 24/7 آنلاین",
        "✅ بدون نیاز به نصب",
        "✅ از هر دستگاه قابل دسترسی",
        "✅ رابط وب زیبا",
        "✅ نصب خودکار",
        "✅ امنیت بالا",
        "✅ استفاده آسان"
    ]
    
    for benefit in benefits:
        print(benefit)
    print()

def main():
    print_welcome()
    print_replit_steps()
    print_files_needed()
    print_api_keys()
    print_troubleshooting()
    print_benefits()
    
    print("🎯 خلاصه:")
    print("1. فایل‌ها را آپلود کنید")
    print("2. کتابخانه‌ها را نصب کنید") 
    print("3. کلیدهای API را اضافه کنید")
    print("4. ربات را اجرا کنید")
    print("5. از رابط وب استفاده کنید")
    print()
    print("🎉 موفق باشید!")

if __name__ == "__main__":
    main()
    input("\nPress Enter to exit...")
