# نصب و اجرای ربات Bitunix - راهنمای کامل
# Bitunix Trading Bot - Complete Installation Guide

## 📦 مرحله 1: کپی فایل‌ها (Copy Files)

فایل‌های ضروری که باید منتقل شوند:
```
Required Files:
├── bitunix_final_test.py      # تست نهایی API
├── network_test.py            # تست شبکه  
├── requirements.txt           # وابستگی‌ها
├── config.py                  # تنظیمات
├── src/                       # کد اصلی
│   ├── __init__.py
│   └── api/
│       ├── __init__.py
│       └── bitunix_client.py  # کلاس اصلی API
└── README_FINAL.md           # راهنما
```

## 🐍 مرحله 2: نصب Python و وابستگی‌ها

### نصب Python:
- Python 3.8 یا بالاتر
- Windows: از [python.org](https://python.org) دانلود کنید
- Linux: `sudo apt install python3 python3-pip`

### نصب کتابخانه‌ها:
```cmd
pip install -r requirements.txt
```

یا دستی:
```cmd
pip install aiohttp asyncio
```

## 🌐 مرحله 3: تست اتصال شبکه

ابتدا اتصال شبکه را تست کنید:
```cmd
python network_test.py
```

### نتایج احتمالی:
- ✅ Google OK + Bitunix/LBank FAIL → **VPN لازم**
- ❌ همه FAIL → **مشکل اینترنت**
- ✅ همه OK → **آماده استفاده**

## 🔑 مرحله 4: تنظیم API

در فایل `bitunix_final_test.py`:

### برای تست ابتدایی (Simulation):
```python
# کدهای پیش‌فرض - نیازی به تغییر نیست
api_key = ""  
secret_key = ""
```

### برای استفاده واقعی (Live Trading):
```python
# این خطوط را تغییر دهید:
api_key = "YOUR_ACTUAL_API_KEY" 
secret_key = "YOUR_ACTUAL_SECRET_KEY"

# این خطوط را comment کنید:
# api_key = ""  
# secret_key = ""
```

## 🚀 مرحله 5: اجرای تست

### تست اولیه (Simulation Mode):
```cmd
python bitunix_final_test.py
```

### نتیجه مورد انتظار:
```
=== Bitunix API Final Test ===
===================================
🔑 API Mode: Simulation
📡 Client: Simulation Mode

🔌 Testing connection...
✅ Connection successful!

💰 Getting account balance...
💰 Account Balance: $1000.00 USDT

📈 Getting BTCUSDT price...
📊 Symbol: BTCUSDT
💰 Current Price: $43493.19
```

## 🔧 عیب‌یابی (Troubleshooting)

### مشکل 1: ModuleNotFoundError
```cmd
pip install aiohttp
```

### مشکل 2: Connection Error
1. VPN را روشن کنید
2. `network_test.py` را اجرا کنید
3. Firewall را بررسی کنید

### مشکل 3: API Error
1. API credentials را بررسی کنید
2. ابتدا در Simulation Mode تست کنید
3. سایت صرافی را بررسی کنید

## 🛡️ نکات امنیتی

### API Keys:
- ⚠️ **هرگز API Keys را در کد share نکنید**
- از Environment Variables استفاده کنید:
```cmd
set BITUNIX_API_KEY=your_key
set BITUNIX_SECRET_KEY=your_secret
```

### VPN:
- صرافی فقط IP شما را می‌بیند
- Robot trading قانونی است
- VPN برای دسترسی به سایت لازم است

## ✅ چک‌لیست آماده‌سازی

قبل از Live Trading:
- [ ] Python نصب شده
- [ ] تمام فایل‌ها کپی شده
- [ ] `requirements.txt` نصب شده
- [ ] `network_test.py` موفقیت‌آمیز
- [ ] `bitunix_final_test.py` در Simulation Mode کار می‌کند
- [ ] VPN برای دسترسی به صرافی فعال است
- [ ] API Keys معتبر و تست شده

## 📞 درصورت مشکل

1. ابتدا Simulation Mode را تست کنید
2. `network_test.py` را اجرا کنید  
3. لاگ خطاها را بررسی کنید
4. VPN/Proxy را بررسی کنید

---
**آخرین بروزرسانی:** ژانویه 2025
**وضعیت کد:** آماده برای استفاده
