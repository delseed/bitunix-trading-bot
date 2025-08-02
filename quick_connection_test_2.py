#!/usr/bin/env python3
"""
تست سریع اتصال API
Quick connection test
"""
import asyncio
import aiohttp
import time
import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

async def quick_test():
    """Quick connection test"""
    print("🚀 Quick Connection Test")
    print("=" * 30)
    
    # API credentials
    api_key = "63b58d63812da6bc2a194b3269da2795"
    secret_key = "365a46e499722b2e92df829e795f61aa"
    
    print(f"🔑 API Key: {api_key[:8]}...")
    
    # Test simple public API first
    print("\n🌐 Testing public API...")
    try:
        timeout = aiohttp.ClientTimeout(total=10)
        async with aiohttp.ClientSession(timeout=timeout) as session:
            url = "https://fapi.bitunix.com/api/v1/futures/market/tickers"
            params = {"symbols": "BTCUSDT"}
            
            print(f"📡 GET {url}")
            start_time = time.time()
            
            async with session.get(url, params=params) as response:
                response_time = time.time() - start_time
                status = response.status
                
                print(f"⏱️ Response time: {response_time:.2f}s")
                print(f"📊 Status: {status}")
                
                if status == 200:
                    data = await response.json()
                    if data.get("code") == 0:
                        print("✅ Public API working!")
                        ticker_data = data.get("data", [])
                        if ticker_data:
                            price = ticker_data[0].get("price", "N/A")
                            print(f"💰 BTC Price: ${price}")
                        
                        # Now test private API
                        print("\n🔐 Testing private API...")
                        from api.bitunix_client import BitunixAPI
                        
                        async with BitunixAPI(api_key=api_key, secret_key=secret_key) as client:
                            print(f"🔧 Client mode: {'Simulation' if client.simulation_mode else 'Live'}")
                            
                            balance_result = await client.get_account_balance()
                            if balance_result.get("code") == 0:
                                data = balance_result.get("data", {})
                                available = data.get("available", "0")
                                print(f"✅ Balance: ${available} USDT")
                                print("🎉 CONNECTION SUCCESSFUL!")
                                return True
                            else:
                                error_msg = balance_result.get("msg", "Unknown error")
                                print(f"❌ Private API error: {error_msg}")
                                return False
                    else:
                        print(f"❌ API error: {data.get('msg')}")
                        return False
                else:
                    text = await response.text()
                    print(f"❌ HTTP error {status}: {text[:100]}")
                    return False
                    
    except asyncio.TimeoutError:
        print("❌ Connection timeout - Check VPN")
        return False
    except Exception as e:
        print(f"❌ Connection error: {e}")
        return False

def main():
    try:
        success = asyncio.run(quick_test())
        if success:
            print("\n🚀 Ready for trading!")
        else:
            print("\n🔧 Check your VPN connection")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()
    input("\nPress Enter to exit...")
