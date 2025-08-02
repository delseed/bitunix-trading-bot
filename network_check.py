import requests
import time

print("🔍 Network & VPN Diagnostic")
print("=" * 30)

# Test 1: Basic internet
print("1. Testing basic internet...")
try:
    response = requests.get("https://httpbin.org/ip", timeout=5)
    if response.status_code == 200:
        ip_info = response.json()
        print(f"✅ Internet OK - Your IP: {ip_info.get('origin')}")
    else:
        print("❌ Internet connection issue")
except:
    print("❌ No internet connection")

# Test 2: Bitunix accessibility
print("\n2. Testing Bitunix accessibility...")
try:
    start = time.time()
    response = requests.get("https://fapi.bitunix.com", timeout=10)
    duration = time.time() - start
    print(f"✅ Bitunix reachable - Response time: {duration:.2f}s")
    print(f"Status: {response.status_code}")
except requests.exceptions.Timeout:
    print("❌ Bitunix timeout - VPN issue")
except requests.exceptions.ConnectionError:
    print("❌ Cannot reach Bitunix - VPN required")
except Exception as e:
    print(f"❌ Error: {e}")

# Test 3: API endpoint
print("\n3. Testing API endpoint...")
try:
    response = requests.get("https://fapi.bitunix.com/api/v1/futures/market/tickers?symbols=BTCUSDT", timeout=15)
    if response.status_code == 200:
        data = response.json()
        if data.get("code") == 0:
            print("✅ API working perfectly!")
            price = data["data"][0]["price"]
            print(f"💰 BTC: ${price}")
        else:
            print(f"❌ API error: {data.get('msg')}")
    else:
        print(f"❌ HTTP error: {response.status_code}")
except Exception as e:
    print(f"❌ API test failed: {e}")

print("\n" + "="*30)
print("💡 If you see timeout/connection errors:")
print("   🔧 Check your VPN")
print("   🌏 Try Singapore/Asia servers")
print("   ⚡ Test different VPN locations")

input("\nPress any key to exit...")
