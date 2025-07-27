## Manual Trading Features Added

✅ **قابلیت‌های جدید اضافه شده:**

### 1. Trading Controls Panel
- **Test Buy Button**: آزمایش دستی خرید
- **Test Sell Button**: آزمایش دستی فروش
- **Close All Button**: بستن همه پوزیشن‌ها
- **Auto Trading Checkbox**: فعال/غیرفعال کردن معاملات خودکار

### 2. Manual Trade Function (`_manual_trade`)
```python
# ویژگی‌ها:
- دریافت کلیدهای API از GUI
- محاسبه قیمت فعلی
- تعیین اندازه تست کوچک (0.001)
- استفاده از leverage محافظه‌کارانه (5x)
- نمایش جزئیات معامله در sentiment_text
- امکان شبیه‌سازی قبل از معامله واقعی
```

### 3. Auto Trading Toggle (`_toggle_auto_trading`)
```python
# عملکرد:
- بررسی وجود کلیدهای API
- فعال/غیرفعال کردن strategy.auto_trading_enabled
- نمایش وضعیت در GUI
- اتصال به سیستم strategy
```

### 4. Position Management (`_close_all_positions`)
```python
# قابلیت‌ها:
- بررسی پوزیشن‌های باز
- نمایش وضعیت پوزیشن‌ها
- آماده برای بستن همه پوزیشن‌ها
```

### 5. Strategy Integration
```python
# در TradingStrategy class:
- auto_trading_enabled flag اضافه شد
- set_auto_trading() method
- در _execute_step() بررسی auto_trading_enabled
- فقط در صورت فعال بودن auto trading معامله انجام می‌شود
```

## نحوه استفاده:

### برای تست دستی:
1. کلیدهای API را وارد کنید
2. سمبل موردنظر را انتخاب کنید
3. روی "Test Buy" یا "Test Sell" کلیک کنید
4. جزئیات در بخش Sentiment Analysis نمایش داده می‌شود

### برای معاملات خودکار:
1. کلیدهای API را وارد کنید
2. تنظیمات ریسک را اعمال کنید  
3. چک‌باکس "Auto Trading" را فعال کنید
4. ربات شروع به معامله خودکار می‌کند

## ایمنی:
- معاملات تست به‌صورت شبیه‌سازی انجام می‌شوند
- اندازه‌های کوچک برای تست
- بررسی کلیدهای API قبل از هر عمل
- امکان توقف فوری معاملات خودکار

⚠️ **نکته مهم:** 
فعلاً معاملات در حالت شبیه‌سازی هستند. برای فعال‌سازی معاملات واقعی، 
باید خط `simulate = True` را به `False` تغییر دهید.
