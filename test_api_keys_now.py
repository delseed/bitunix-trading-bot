import requests
import time
import hashlib
import hmac
from urllib.parse import urlencode

print("🔌 Testing Bitunix Connection with Your API Keys...")
print("=" * 50)

# Your NEW API credentials
API_KEY = "63b58d63812da6bc2a194b3269da2795"
SECRET_KEY = "365a46e499722b2e92df829e795f61aa"

print(f"🔑 API Key: {API_KEY[:8]}...{API_KEY[-8:]}")

# Test 1: Public API
print("\n📊 Step 1: Testing Public API...")
try:
    url = "https://fapi.bitunix.com/api/v1/futures/market/tickers"
    params = {"symbols": "BTCUSDT"}
    
    print(f"📡 GET {url}")
    
    start_time = time.time()
    response = requests.get(url, params=params, timeout=15)
    response_time = time.time() - start_time
    
    print(f"⏱️ Response time: {response_time:.2f} seconds")
    print(f"📊 Status: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        if data.get("code") == 0:
            print("✅ Public API working!")
            ticker_data = data.get("data", [])
            if ticker_data:
                price = ticker_data[0].get("price", "N/A")
                print(f"💰 BTC Price: ${price}")
                
                # Test 2: Private API
                print("\n🔐 Step 2: Testing Private API (Account Balance)...")
                
                # Create signature for private endpoint
                timestamp = str(int(time.time() * 1000))
                query_string = f"timestamp={timestamp}"
                
                signature = hmac.new(
                    SECRET_KEY.encode('utf-8'),
                    query_string.encode('utf-8'),
                    hashlib.sha256
                ).hexdigest()
                
                headers = {
                    'X-BX-APIKEY': API_KEY,
                    'Content-Type': 'application/json'
                }
                
                balance_url = f"https://fapi.bitunix.com/api/v1/futures/account/balance?{query_string}&signature={signature}"
                
                print(f"📡 GET Balance API...")
                balance_response = requests.get(balance_url, headers=headers, timeout=15)
                
                print(f"📊 Status: {balance_response.status_code}")
                
                if balance_response.status_code == 200:
                    balance_data = balance_response.json()
                    if balance_data.get("code") == 0:
                        account_data = balance_data.get("data", {})
                        available = account_data.get("available", "0")
                        print(f"✅ Account Balance: ${available} USDT")
                        print("\n🎉 ALL TESTS PASSED!")
                        print("✅ Your API keys are working perfectly!")
                    else:
                        error_msg = balance_data.get("msg", "Unknown error")
                        print(f"❌ Balance API error: {error_msg}")
                        if "signature" in error_msg.lower():
                            print("🔧 Signature issue - trying different format...")
                        else:
                            print("🔧 Check your API key permissions")
                else:
                    print(f"❌ Balance API HTTP error: {balance_response.status_code}")
                    print(f"Response: {balance_response.text[:200]}")
        else:
            print(f"❌ Public API error: {data.get('msg')}")
    else:
        print(f"❌ Public API HTTP error: {response.status_code}")
        
except requests.exceptions.Timeout:
    print("❌ Connection timeout!")
    print("🔧 Your VPN might be slow - try different server")
except requests.exceptions.ConnectionError:
    print("❌ Connection failed!")
    print("🔧 Check VPN connection to Asia/Singapore")
except Exception as e:
    print(f"❌ Unexpected error: {e}")

print("\n" + "="*50)
input("Press Enter to exit...")
