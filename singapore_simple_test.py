#!/usr/bin/env python3
"""
تست ساده Singapore
Simple Singapore test
"""
import requests
import time

def test_singapore():
    """Test Singapore VPN with requests"""
    print("🇸🇬 Testing Singapore VPN")
    print("=" * 30)
    
    url = "https://fapi.bitunix.com/api/v1/futures/market/tickers"
    params = {"symbols": "BTCUSDT"}
    
    print("📡 Connecting...")
    
    try:
        start_time = time.time()
        
        response = requests.get(
            url, 
            params=params, 
            timeout=10
        )
        
        end_time = time.time()
        
        print(f"⚡ Time: {(end_time - start_time)*1000:.0f}ms")
        print(f"📊 Status: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            if data.get('code') == 0:
                tickers = data.get('data', [])
                if tickers:
                    price = tickers[0].get('price')
                    print(f"🎉 SUCCESS! BTC: ${price}")
                    print("✅ SINGAPORE VPN WORKING!")
                    return True
        else:
            print(f"❌ HTTP {response.status_code}")
            
    except requests.exceptions.Timeout:
        print("⏰ Timeout")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    return False

if __name__ == "__main__":
    success = test_singapore()
    
    if success:
        print("\n🚀 Ready for live trading!")
    else:
        print("\n🔄 Keep trying different servers")
    
    input("\nPress Enter...")
