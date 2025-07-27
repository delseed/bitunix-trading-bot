# 🚀 راهنمای آپلود به GitHub

## وضعیت فعلی ✅
پروژه شما کاملاً آماده آپلود به GitHub است!

## 📋 مراحل آپلود:

### 1️⃣ ایجاد Repository در GitHub:
1. به https://github.com بروید
2. روی "New repository" کلیک کنید
3. نام repository: `bitunix-trading-bot`
4. توضیحات: `Professional cryptocurrency futures trading bot for Bitunix exchange`
5. Public یا Private انتخاب کنید
6. **توجه:** README و .gitignore را تیک نزنید (ما خودمان داریم)
7. "Create repository" کلیک کنید

### 2️⃣ اتصال و آپلود:
در terminal اجرا کنید (USERNAME خود را جایگزین کنید):

```bash
git remote add origin https://github.com/USERNAME/bitunix-trading-bot.git
git push -u origin main
```

### 3️⃣ تنظیمات نهایی:
1. `README_GITHUB.md` را به `README.md` تغییر نام دهید
2. در README.md، YOURUSERNAME را با نام کاربری GitHub خود جایگزین کنید
3. اگر خواستید، screenshots اضافه کنید

## 🎯 نتیجه:
پس از آپلود، پروژه شما در دسترس عموم قرار می‌گیرد و دیگران می‌توانند:
- کد را clone کنند
- Issue های جدید ایجاد کنند  
- Pull request ارسال کنند
- Bot را استفاده کنند

## 🔑 نکات امنیتی:
- ✅ تمام API keys حذف شده
- ✅ فایل‌های حساس در .gitignore
- ✅ فقط کدهای عمومی آپلود می‌شود

## 📞 پشتیبانی:
پس از آپلود، در صفحه GitHub می‌توانید:
- Issues ایجاد کنید
- Wiki اضافه کنید
- Releases منتشر کنید
