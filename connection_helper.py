#!/usr/bin/env python3
"""
Configuration helper for connecting to Bitunix exchange
"""
import sys
import os

def show_connection_options():
    """Show different ways to connect to Bitunix"""
    print("=" * 60)
    print("🌐 راه‌حل‌های اتصال به صرافی Bitunix")
    print("=" * 60)
    
    print("\n1️⃣ استفاده از VPN (بهترین راه‌حل):")
    print("   - VPN ایرانی یا خارجی فعال کنید")
    print("   - سپس python quick_price_test.py اجرا کنید")
    
    print("\n2️⃣ تغییر DNS:")
    print("   - DNS را به 8.8.8.8 یا 1.1.1.1 تغییر دهید")
    print("   - Network settings > Change adapter options")
    
    print("\n3️⃣ استفاده از Proxy:")
    print("   - اگر proxy دارید، در کد اضافه کنید")
    
    print("\n4️⃣ حالت شبیه‌سازی (فعلاً بهترین گزینه):")
    print("   - برای تست و توسعه از simulation mode استفاده کنید")
    
    print("\n5️⃣ تست از شبکه دیگر:")
    print("   - موبایل hotspot یا شبکه دیگر امتحان کنید")
    
    print("\n" + "=" * 60)
    
def check_current_mode():
    """Check if API keys are set for live mode"""
    try:
        with open("quick_price_test.py", "r", encoding="utf-8") as f:
            content = f.read()
            
        if 'api_key = ""' in content:
            print("📊 فعلاً در حالت Simulation هستید")
            print("✅ برای تست و یادگیری مناسب است")
        else:
            print("🔗 در حالت Live Trading تنظیم شده")
            print("⚠️ نیاز به اتصال اینترنت مناسب دارد")
            
    except Exception as e:
        print(f"❌ خطا در خواندن فایل: {e}")

def switch_to_simulation():
    """Switch to simulation mode"""
    try:
        with open("quick_price_test.py", "r", encoding="utf-8") as f:
            content = f.read()
        
        # Replace live credentials with empty ones
        content = content.replace(
            'api_key = "a605af7d5b14a55eaccb6f0327874409"',
            'api_key = ""  # "a605af7d5b14a55eaccb6f0327874409"'
        )
        content = content.replace(
            'secret_key = "540c7b8f0d58d7aa506a28d6ff91131b"',
            'secret_key = ""  # "540c7b8f0d58d7aa506a28d6ff91131b"'
        )
        
        with open("quick_price_test.py", "w", encoding="utf-8") as f:
            f.write(content)
            
        print("✅ تبدیل به حالت Simulation انجام شد")
        print("🚀 حالا python quick_price_test.py اجرا کنید")
        
    except Exception as e:
        print(f"❌ خطا در تغییر حالت: {e}")

def switch_to_live():
    """Switch to live trading mode"""
    try:
        with open("quick_price_test.py", "r", encoding="utf-8") as f:
            content = f.read()
        
        # Replace empty credentials with live ones
        content = content.replace(
            'api_key = ""  # "a605af7d5b14a55eaccb6f0327874409"',
            'api_key = "a605af7d5b14a55eaccb6f0327874409"'
        )
        content = content.replace(
            'secret_key = ""  # "540c7b8f0d58d7aa506a28d6ff91131b"',
            'secret_key = "540c7b8f0d58d7aa506a28d6ff91131b"'
        )
        
        with open("quick_price_test.py", "w", encoding="utf-8") as f:
            f.write(content)
            
        print("✅ تبدیل به حالت Live Trading انجام شد")
        print("⚠️ اطمینان حاصل کنید VPN فعال است")
        print("🚀 حالا python quick_price_test.py اجرا کنید")
        
    except Exception as e:
        print(f"❌ خطا در تغییر حالت: {e}")

def main():
    """Main menu"""
    while True:
        print("\n" + "=" * 50)
        print("🎛️ مدیریت اتصال به صرافی Bitunix")
        print("=" * 50)
        
        check_current_mode()
        
        print("\nگزینه‌ها:")
        print("1. نمایش راه‌حل‌های اتصال")
        print("2. تبدیل به حالت Simulation")
        print("3. تبدیل به حالت Live Trading") 
        print("4. اجرای تست")
        print("5. خروج")
        
        choice = input("\nگزینه مورد نظر را انتخاب کنید (1-5): ").strip()
        
        if choice == "1":
            show_connection_options()
        elif choice == "2":
            switch_to_simulation()
        elif choice == "3":
            switch_to_live()
        elif choice == "4":
            print("\n🚀 اجرای تست...")
            os.system("python quick_price_test.py")
        elif choice == "5":
            print("خروج...")
            break
        else:
            print("❌ گزینه نامعتبر!")

if __name__ == "__main__":
    main()
