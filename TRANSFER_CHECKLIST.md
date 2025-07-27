# فایل‌های ضروری برای انتقال پروژه
# Essential Files for Project Transfer

## 📋 فایل‌های اجباری (Required Files):

### فایل‌های اصلی (Main Files):
- bitunix_final_test.py          # تست نهایی API ✅
- network_test.py                # تست اتصال شبکه ✅  
- requirements.txt               # وابستگی‌های Python ✅
- config.py                      # تنظیمات پایه ✅

### فولدر src (Source Code):
- src/__init__.py                # فایل init ✅
- src/api/__init__.py            # فایل init API ✅
- src/api/bitunix_client.py      # کلاس اصلی API ✅

### فایل‌های راهنما (Documentation):
- README_FINAL.md                # راهنمای استفاده ✅
- INSTALLATION_GUIDE.md          # راهنمای نصب ✅
- TRANSFER_CHECKLIST.md          # این فایل ✅

### فایل‌های اجرایی (Run Files):
- run_final_test.bat             # اجرای خودکار تست ✅

## 📁 ساختار فولدر (Folder Structure):

```
BitunixBot/
├── bitunix_final_test.py
├── network_test.py  
├── requirements.txt
├── config.py
├── run_final_test.bat
├── README_FINAL.md
├── INSTALLATION_GUIDE.md
├── TRANSFER_CHECKLIST.md
└── src/
    ├── __init__.py
    └── api/
        ├── __init__.py
        └── bitunix_client.py
```

## ✅ چک‌لیست انتقال (Transfer Checklist):

### قبل از کپی:
- [ ] همه فایل‌های بالا موجود است
- [ ] ساختار فولدر درست است
- [ ] فایل requirements.txt کامل است

### بعد از کپی:
- [ ] Python 3.8+ نصب شده
- [ ] `pip install -r requirements.txt` اجرا شده
- [ ] `python network_test.py` تست شده
- [ ] `python bitunix_final_test.py` در Simulation Mode کار می‌کند

### برای Live Trading:
- [ ] VPN/Proxy فعال است
- [ ] API credentials در bitunix_final_test.py قرار داده شده
- [ ] اتصال شبکه با `network_test.py` تایید شده
- [ ] تست Live API موفقیت‌آمیز بوده

## 🚫 فایل‌های غیرضروری (Not Needed):

این فایل‌ها برای deployment نیاز نیست:
- __pycache__/ folders
- build/ folders  
- *.pyc files
- test files (جز final_test)
- debug files
- old files

## 📞 نکات مهم:

1. **API Keys**: هرگز در کد اصلی نگه ندارید
2. **Network**: ابتدا network_test.py را اجرا کنید  
3. **Simulation**: ابتدا در حالت Simulation تست کنید
4. **VPN**: برای دسترسی به صرافی لازم است

---
**تاریخ:** ژانویه 2025
**وضعیت:** آماده انتقال ✅
