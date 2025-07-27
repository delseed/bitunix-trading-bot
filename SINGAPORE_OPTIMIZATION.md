# 🇸🇬 Singapore VPN - راهنمای بهینه‌سازی

## 🔧 تنظیمات بهینه برای Singapore:

### 1. VPN Settings:
- **Protocol**: OpenVPN TCP (نه UDP)
- **Port**: 443 یا 1194
- **Encryption**: AES-256
- **DNS**: 1.1.1.1 و 8.8.8.8

### 2. Network Optimization:
```cmd
# Windows DNS flush
ipconfig /flushdns

# Set DNS to Cloudflare
netsh interface ip set dns "Wi-Fi" static 1.1.1.1
netsh interface ip set dns "Wi-Fi" static 8.8.8.8 index=2
```

### 3. Singapore Server Tips:
- **بهترین زمان**: ساعات کاری آسیا (صبح ایران)
- **Ping انتظاری**: 150-300ms طبیعی است
- **Timeout**: حداقل 10-15 ثانیه تنظیم کنید

## 🚀 تست مرحله‌ای:

### مرحله 1: DNS Test
```python
# Test if DNS resolves
nslookup fapi.bitunix.com
```

### مرحله 2: Basic Connectivity
```python
# Test basic HTTP
ping fapi.bitunix.com
```

### مرحله 3: API Test
```python
# Run your bot with longer timeout
python quick_price_test.py
```

## 💡 اگر Singapore کار نکرد:

### سرورهای جایگزین:
1. **🇭🇰 Hong Kong** - بهترین برای آسیا
2. **🇯🇵 Japan** - سرعت بالا
3. **🇦🇺 Australia** - پایدار
4. **🇹🇭 Thailand** - نزدیک به Singapore

## ⏰ نکات مهم:
- صبر کنید، اولین بار ممکن است 30-60 ثانیه طول بکشد
- بعد از اتصال اول، سرعت بالا می‌رود
- هر بار VPN تغییر کنید، cache پاک کنید

## 🎯 هدف:
**یک بار وصل شد، برای همیشه کار خواهد کرد!**
