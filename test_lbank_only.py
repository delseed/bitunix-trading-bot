#!/usr/bin/env python3
"""
تست مستقل فقط برای LBank API - بدون Bitunix
"""
import asyncio
import aiohttp
import time
import hashlib
from urllib.parse import urlencode

async def test_lbank_public():
    """تست Public API LBank"""
    print("=== LBank Public API Test ===")
    print("=" * 35)
    
    try:
        async with aiohttp.ClientSession() as session:
            url = 'https://api.lbkex.net/v2/ticker.do'
            params = {'symbol': 'btc_usdt'}
            
            print("📡 Calling LBank ticker API...")
            print(f"🌐 URL: {url}")
            
            timeout = aiohttp.ClientTimeout(total=15)
            async with session.get(url, params=params, timeout=timeout) as resp:
                print(f"📊 Status: {resp.status}")
                
                if resp.status == 200:
                    data = await resp.json()
                    print(f"✅ Response: {data}")
                    
                    if data.get('result'):
                        ticker = data['data'][0]['ticker']
                        price = ticker.get('latest', 'N/A')
                        vol = ticker.get('vol', 'N/A')
                        change = ticker.get('change', 'N/A')
                        
                        print(f"\n💰 BTC/USDT: ${price}")
                        print(f"📊 Volume: {vol}")
                        print(f"📈 Change: {change}")
                        return True
                    else:
                        print(f"❌ API Error: {data}")
                        return False
                else:
                    print(f"❌ HTTP Error: {resp.status}")
                    return False
                    
    except asyncio.TimeoutError:
        print("⏰ Timeout - شبکه آهسته")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

async def test_lbank_private():
    """تست Private API LBank"""
    print("\n=== LBank Private API Test ===")
    print("=" * 36)
    
    api_key = "6b45e73f-f2ca-46bb-8d68-28c558344350"
    # برای تست ساده فقط از MD5 استفاده می‌کنیم
    secret = "test_secret"  # این یک تست ساده است
    
    try:
        async with aiohttp.ClientSession() as session:
            url = 'https://api.lbkex.net/v2/supplement/user_info.do'
            
            params = {
                'api_key': api_key,
                'timestamp': str(int(time.time() * 1000))
            }
            
            # signature ساده برای تست
            param_str = urlencode(sorted(params.items()))
            signature = hashlib.md5((param_str + secret).encode()).hexdigest()
            params['sign'] = signature
            
            print(f"📝 Calling: {url}")
            
            timeout = aiohttp.ClientTimeout(total=15)
            async with session.post(url, data=params, timeout=timeout) as resp:
                print(f"📊 Status: {resp.status}")
                
                if resp.status == 200:
                    data = await resp.json()
                    print(f"📄 Response: {data}")
                    return True
                else:
                    print(f"❌ HTTP Error: {resp.status}")
                    return False
                    
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

async def main():
    """Main test function"""
    print("🚀 Starting LBank API Test...")
    print("🔧 فقط LBank - بدون Bitunix")
    
    # تست Public API
    public_ok = await test_lbank_public()
    
    # تست Private API
    private_ok = await test_lbank_private()
    
    print("\n" + "=" * 40)
    print("📊 LBank Test Results:")
    print(f"Public API: {'✅ Working' if public_ok else '❌ Failed'}")
    print(f"Private API: {'✅ Working' if private_ok else '❌ Failed'}")
    
    if public_ok:
        print("\n🎉 LBank Public API کار می‌کند!")
        if private_ok:
            print("✅ Private API هم کار می‌کند!")
        else:
            print("⚠️ Private API نیاز به تنظیم دارد")
    else:
        print("\n❌ LBank اتصال ندارد")
        print("💡 شبکه یا VPN را بررسی کنید")

def main_sync():
    """Main function"""
    print("🚀 Starting LBank API Test...")
    
    try:
        asyncio.run(main())
        
    except Exception as e:
        print(f"❌ Main error: {e}")
    
    print("\n=== Test Complete ===")

if __name__ == "__main__":
    main_sync()
    input("\nPress Enter to exit...")
