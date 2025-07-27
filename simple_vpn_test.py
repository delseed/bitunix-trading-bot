#!/usr/bin/env python3
"""
تست ساده با requests برای VPN آلمان
Simple requests test for German VPN
"""
import requests
import time

def simple_test():
    """Simple test with requests"""
    print("🇩🇪 Testing German VPN with requests")
    print("=" * 40)
    
    url = "https://fapi.bitunix.com/api/v1/futures/market/tickers"
    params = {"symbols": "BTCUSDT"}
    
    print("📡 Sending request...")
    
    try:
        start_time = time.time()
        
        response = requests.get(
            url, 
            params=params, 
            timeout=5  # 5 second timeout
        )
        
        end_time = time.time()
        
        print(f"⚡ Response time: {(end_time - start_time)*1000:.2f}ms")
        print(f"📊 Status: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Success: {data.get('msg')}")
            
            if data.get('code') == 0:
                tickers = data.get('data', [])
                if tickers:
                    price = tickers[0].get('price')
                    print(f"🎉 BTC Price: ${price}")
                    print("✅ GERMAN VPN WORKING!")
                    return True
        else:
            print(f"❌ HTTP Error: {response.status_code}")
            
    except requests.exceptions.Timeout:
        print("⏰ Timeout - VPN server not working")
    except requests.exceptions.ConnectionError:
        print("🔌 Connection Error - try different server")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    return False

if __name__ == "__main__":
    success = simple_test()
    
    if success:
        print("\n🎉 VPN Working! Continue with live trading")
    else:
        print("\n🔄 Try different VPN servers:")
        print("🇸🇬 Singapore") 
        print("🇭🇰 Hong Kong")
        print("🇳🇱 Netherlands")
    
    input("\nPress Enter to exit...")
