# 🚀 راهنمای کامل بارگزاری روی Replit

## 📋 مراحل بارگزاری:

### 1️⃣ ایجاد Replit جدید
1. به https://replit.com بروید
2. روی **"Create Repl"** کلیک کنید
3. **"Python"** را انتخاب کنید
4. نام: `bitunix-trading-bot`
5. **"Create Repl"** کلیک کنید

### 2️⃣ آپلود فایل‌ها
فایل‌های زیر را در Replit آپلود کنید:

#### 📂 فایل‌های اصلی:
- `main_replit.py` (فایل اصلی برای Replit)
- `config.py`
- `requirements_replit.txt`
- `replit_setup.py`

#### 📁 پوشه src/ کامل:
- `src/api/bitunix_client.py`
- `src/api/__init__.py`
- `src/gui/main_window.py`
- `src/gui/__init__.py`
- `src/indicators/technical_analysis.py`
- `src/indicators/__init__.py`
- `src/strategy/trading_strategy.py`
- `src/strategy/__init__.py`
- `src/__init__.py`

### 3️⃣ نصب وابستگی‌ها
در Shell ترمینال Replit:
```bash
pip install -r requirements_replit.txt
```

### 4️⃣ تنظیم متغیرهای محیطی
در Replit، روی 🔒 **"Secrets"** کلیک کنید:
- **Key**: `BITUNIX_API_KEY`
- **Value**: `63b58d63812da6bc2a194b3269da2795`

- **Key**: `BITUNIX_SECRET_KEY`  
- **Value**: `365a46e499722b2e92df829e795f61aa`

### 5️⃣ اجرای ربات
```bash
python main_replit.py
```

یا در main.py کد زیر را بگذارید:
```python
import main_replit
```

### 6️⃣ دسترسی به رابط وب
پس از اجرا، ربات در آدرس زیر قابل دسترس است:
```
https://your-repl-name.username.repl.co
```

## 🌟 مزایای Replit:

### ✅ مزایا:
- **24/7 Online**: ربات همیشه آنلاین
- **No Setup**: بدون نیاز به نصب محلی
- **Web Interface**: رابط تحت وب
- **Easy Sharing**: اشتراک‌گذاری آسان
- **Auto Save**: ذخیره خودکار
- **Collaboration**: همکاری تیمی

### 🔧 ویژگی‌های Replit Version:
- **Web-based GUI**: رابط تحت وب
- **Real-time Updates**: به‌روزرسانی لحظه‌ای
- **Mobile Friendly**: سازگار با موبایل
- **Cloud Storage**: ذخیره ابری
- **Always Accessible**: همیشه در دسترس

## 📊 نحوه استفاده:

### 🔌 اتصال API:
1. روی **"Connect API"** کلیک کنید
2. وضعیت اتصال بررسی می‌شود
3. اگر VPN نداشته باشید، **Simulation Mode** فعال می‌شود

### ▶️ شروع ربات:
1. روی **"Start Bot"** کلیک کنید
2. ربات شروع به کار می‌کند
3. قیمت‌ها به‌روزرسانی می‌شوند

### ⏹️ توقف ربات:
1. روی **"Stop Bot"** کلیک کنید
2. ربات متوقف می‌شود

## 🔒 امنیت:
- کلیدهای API در Secrets ذخیره می‌شوند
- دسترسی فقط از طریق Replit
- کد منبع محافظت شده

## 📱 دسترسی موبایل:
- از هر دستگاه قابل دسترس
- رابط واکنش‌گرا
- کنترل کامل از موبایل

## 🛠️ عیب‌یابی:
اگر مشکلی بود:
1. Shell را چک کنید
2. Secrets را بررسی کنید
3. `python replit_setup.py` اجرا کنید

## 🎉 آماده استفاده!
پس از آپلود و تنظیم، ربات شما:
- ✅ در Replit آماده
- ✅ با رابط وب
- ✅ قابل دسترس از همه جا
- ✅ همیشه آنلاین

**موفق باشید! 🚀**
