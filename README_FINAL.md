# Bitunix Trading Bot - Final Clean Version

## 📁 فایل‌های کلیدی (Key Files)

### 1. `bitunix_final_test.py` - تست نهایی API
- تست کامل اتصال Bitunix
- نمایش موجودی حساب
- دریافت قیمت‌های بازار
- نسخه تمیز بدون کد اضافی

### 2. `network_test.py` - تست شبکه
- بررسی اتصال اینترنت
- تست دسترسی به صرافی‌ها
- تشخیص مشکلات شبکه

### 3. `src/api/bitunix_client.py` - Client اصلی
- کلاس اصلی اتصال به Bitunix
- Authentication و Signature
- همه توابع API

## 🚀 نحوه استفاده (How to Use)

### ✅ تست شبکه:
```cmd
python network_test.py
```

### ✅ تست API (Simulation Mode):
```cmd
python bitunix_final_test.py
```

### ✅ تست API (Live Mode):
در فایل `bitunix_final_test.py` خطوط زیر را تغییر دهید:
```python
# این خطوط را uncomment کنید:
api_key = "your_api_key_here" 
secret_key = "your_secret_key_here"

# این خطوط را comment کنید:
# api_key = ""  
# secret_key = ""
```

## 🔒 امنیت (Security)

### API Keys:
- هرگز API Keys را در کد اصلی نگه ندارید
- از متغیرهای محیطی (Environment Variables) استفاده کنید
- فایل‌های حاوی API Key را در `.gitignore` قرار دهید

### VPN/Proxy:
- صرافی متوجه VPN نمی‌شود
- فقط IP address شما را می‌بیند
- Robot trading کاملاً قانونی است

## 🛠️ عیب‌یابی (Troubleshooting)

### مشکل اتصال:
1. ابتدا `network_test.py` اجرا کنید
2. اگر Google کار کرد ولی صرافی‌ها نه → VPN لازم
3. اگر هیچ‌کدام کار نکرد → مشکل اینترنت

### خطای API:
1. API credentials را بررسی کنید
2. در Simulation Mode تست کنید
3. لاگ‌های خطا را بررسی کنید

## 📋 وضعیت پروژه (Project Status)

✅ **کامل شده:**
- Authentication و Signature
- API Client کامل
- Simulation Mode
- Error Handling
- نسخه تمیز و نهایی

⏳ **نیاز به حل:**
- اتصال شبکه (VPN/Proxy)
- Live API testing

🎯 **آماده برای:**
- تست در محیط‌های مختلف
- Live trading (زمانی که شبکه کار کند)
- ادامه توسعه strategy

## 📞 پشتیبانی (Support)

اگر در محیط دیگری تست کردید و نتیجه متفاوت بود، لطفاً اطلاع دهید:
- نتیجه `network_test.py`
- نتیجه `bitunix_final_test.py`
- نوع اتصال (VPN/Direct)
