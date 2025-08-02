#!/usr/bin/env python3
"""
تست سریع VPN جدید
Quick test for new VPN
"""
import asyncio
import aiohttp
import json
import time

async def test_new_vpn():
    """Test new VPN connection"""
    print("🌐 Testing New VPN Connection")
    print("=" * 50)
    
    # Test 1: Simple public endpoint
    print("📡 Step 1: Testing public endpoint...")
    start_time = time.time()
    
    try:
        timeout = aiohttp.ClientTimeout(total=8)
        async with aiohttp.ClientSession(timeout=timeout) as session:
            url = "https://fapi.bitunix.com/api/v1/futures/market/tickers"
            params = {"symbols": "BTCUSDT"}
            
            async with session.get(url, params=params) as response:
                end_time = time.time()
                response_time = end_time - start_time
                
                print(f"⚡ Response time: {response_time:.2f}s")
                print(f"📊 Status: {response.status}")
                
                if response.status == 200:
                    response_text = await response.text()
                    result = json.loads(response_text)
                    
                    if result.get("code") == 0:
                        data = result.get("data", [])
                        if data:
                            price = data[0].get("price")
                            print(f"🎉 SUCCESS! VPN is working!")
                            print(f"💰 BTC Price: ${price}")
                            return True
                    else:
                        print(f"❌ API Error: {result.get('msg')}")
                else:
                    print(f"❌ HTTP Error: {response.status}")
                    
    except asyncio.TimeoutError:
        print("⏰ Timeout - VPN might be slow")
        return False
    except Exception as e:
        print(f"❌ Connection Error: {e}")
        return False
    
    return False

async def test_private_api():
    """Test private API with new keys"""
    print("\n🔐 Step 2: Testing private API...")
    
    # New API credentials
    api_key = "63b58d63812da6bc2a194b3269da2795"
    secret_key = "365a46e499722b2e92df829e795f61aa"
    
    import hashlib
    import random
    import string
    
    # Generate signature
    timestamp = str(int(time.time() * 1000))
    nonce = ''.join(random.choices(string.ascii_letters + string.digits, k=32))
    
    # Try simple signature format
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
    
    try:
        timeout = aiohttp.ClientTimeout(total=8)
        async with aiohttp.ClientSession(timeout=timeout) as session:
            url = "https://fapi.bitunix.com/api/v1/futures/account"
            params = {"marginCoin": "USDT"}
            
            async with session.get(url, params=params, headers=headers) as response:
                response_text = await response.text()
                print(f"📊 Status: {response.status}")
                
                if response.status == 200:
                    result = json.loads(response_text)
                    code = result.get("code")
                    msg = result.get("msg")
                    
                    if code == 0:
                        print("✅ Private API working!")
                        data = result.get("data", {})
                        available = data.get("available", "0")
                        print(f"💰 Balance: ${available} USDT")
                        return True
                    else:
                        print(f"⚠️ API Response: Code={code}, Msg={msg}")
                        if code == 10007:
                            print("🔧 Signature error - need to fix format")
                        return False
                else:
                    print(f"❌ HTTP Error: {response.status}")
                    print(f"📄 Response: {response_text[:200]}")
                    
    except Exception as e:
        print(f"❌ Private API Error: {e}")
        return False
    
    return False

async def main():
    """Main test function"""
    print("🚀 Testing New VPN + New API Keys")
    print("=" * 60)
    
    # Test public API first
    public_ok = await test_new_vpn()
    
    if public_ok:
        print("\n✅ Public API working with new VPN!")
        
        # Test private API
        private_ok = await test_private_api()
        
        if private_ok:
            print("\n🎉 EVERYTHING WORKING!")
            print("✅ New VPN: Working")
            print("✅ Public API: Working") 
            print("✅ Private API: Working")
            print("✅ API Keys: Valid")
            print("\n🚀 Ready for live trading!")
        else:
            print("\n⚠️ Mixed results:")
            print("✅ New VPN: Working")
            print("✅ Public API: Working")
            print("❌ Private API: Signature issue")
            print("🔧 Need to fix signature format")
    else:
        print("\n❌ VPN connection still has issues")
        print("💡 Try different VPN server or location")

if __name__ == "__main__":
    asyncio.run(main())
    input("\nPress Enter to exit...")
