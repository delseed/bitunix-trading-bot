#!/usr/bin/env python3
"""
تست خیلی سریع VPN جدید
Very quick NEW VPN test
"""
import requests
import time

def quick_new_vpn_test():
    """Quick NEW VPN test with requests"""
    print("⚡ Quick NEW VPN Test")
    print("=" * 30)
    
    url = "https://fapi.bitunix.com/api/v1/futures/market/tickers"
    params = {"symbols": "BTCUSDT"}
    
    print("📡 Testing NEW VPN connection...")
    
    try:
        start_time = time.time()
        response = requests.get(
            url, 
            params=params, 
            timeout=5  # 5 second timeout
        )
        end_time = time.time()
        
        response_time = end_time - start_time
        print(f"⚡ Response time: {response_time:.2f}s")
        print(f"📊 Status: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            if data.get('code') == 0:
                tickers = data.get('data', [])
                if tickers:
                    price = tickers[0].get('price')
                    print(f"🎉 SUCCESS! NEW VPN Working!")
                    print(f"💰 BTC: ${price}")
                    return True
            else:
                print(f"❌ API Error: {data.get('msg')}")
        else:
            print(f"❌ HTTP Error: {response.status_code}")
            
    except requests.exceptions.Timeout:
        print("⏰ Timeout - NEW VPN not working yet")
    except requests.exceptions.ConnectionError:
        print("🔌 Connection failed - check NEW VPN")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    return False

def test_with_new_api_keys():
    """Test private API with NEW API keys"""
    print("\n🔐 Testing Private API with NEW keys...")
    
    # NEW API credentials
    api_key = "63b58d63812da6bc2a194b3269da2795"
    secret_key = "365a46e499722b2e92df829e795f61aa"
    
    print(f"🔑 Using: {api_key[:8]}...{api_key[-8:]}")
    
    import hashlib
    import random
    import string
    
    timestamp = str(int(time.time() * 1000))
    nonce = ''.join(random.choices(string.ascii_letters + string.digits, k=32))
    
    # Simple signature format
    query_params = "marginCoin=USDT"
    sign_input = nonce + timestamp + query_params + secret_key
    signature = hashlib.sha256(sign_input.encode('utf-8')).hexdigest()
    
    headers = {
        'api-key': api_key,
        'nonce': nonce,
        'timestamp': timestamp,
        'sign': signature,
        'Content-Type': 'application/json'
    }
    
    url = "https://fapi.bitunix.com/api/v1/futures/account"
    params = {"marginCoin": "USDT"}
    
    try:
        print("📡 Sending private API request...")
        response = requests.get(
            url,
            params=params,
            headers=headers,
            timeout=8
        )
        
        print(f"📊 Status: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            code = data.get("code")
            msg = data.get("msg")
            
            print(f"📋 API Response: Code={code}, Msg={msg}")
            
            if code == 0:
                print("✅ Private API working with NEW keys!")
                balance_data = data.get("data", {})
                available = balance_data.get("available", "0")
                print(f"💰 Balance: ${available} USDT")
                return True
            else:
                print(f"❌ API Error: Code={code}, Msg={msg}")
                if code == 10007:
                    print("🔧 Signature error - trying different format...")
        else:
            print(f"❌ HTTP Error: {response.status_code}")
            print(f"📄 Response: {response.text[:100]}...")
            
    except Exception as e:
        print(f"❌ Private API Error: {e}")
    
    return False

def main():
    print("🚀 Quick Test: NEW VPN + NEW Keys")
    print("=" * 50)
    
    # Test 1: Public API
    public_ok = quick_new_vpn_test()
    
    if public_ok:
        print("\n✅ NEW VPN is working!")
        
        # Test 2: Private API
        private_ok = test_with_new_api_keys()
        
        if private_ok:
            print("\n🎉 COMPLETE SUCCESS!")
            print("✅ NEW VPN: Working")
            print("✅ Public API: Working")
            print("✅ Private API: Working")
            print("✅ NEW API Keys: Valid")
            print("\n🚀 READY FOR LIVE TRADING!")
        else:
            print("\n⚠️ Partial success:")
            print("✅ NEW VPN: Working")
            print("✅ Public API: Working")
            print("❌ Private API: Signature needs fixing")
    else:
        print("\n❌ NEW VPN still not working")
        print("💡 Try different server location")

if __name__ == "__main__":
    main()
    input("\nPress Enter to exit...")
