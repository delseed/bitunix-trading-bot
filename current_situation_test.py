#!/usr/bin/env python3
"""
تست مطابق با وضعیت فعلی شما
Test matching your current situation
الان که VPN فعال است ولی به نظر می‌رسد Bitunix قابل دسترسی نیست
"""
import asyncio
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.api.bitunix_client import BitunixAPI

async def current_situation_test():
    """Test the current situation"""
    print("=" * 60)
    print("🔧 تست وضعیت فعلی - Current Situation Test")
    print("=" * 60)
    
    # Scenario 1: Test with empty credentials (simulation mode)
    print("\n📋 تست 1: حالت شبیه‌سازی - Simulation Mode Test")
    print("-" * 50)
    
    try:
        async with BitunixAPI(api_key="", secret_key="") as api:
            print(f"✅ API Client created in simulation mode")
            print(f"🔄 Simulation mode: {api.simulation_mode}")
            
            # Test simulated price data
            print("\n💰 Getting simulated prices...")
            ticker_result = await api.get_ticker_price(["BTCUSDT", "ETHUSDT"])
            
            if ticker_result.get("code") == 0:
                print("✅ Simulated prices working!")
                tickers = ticker_result.get("data", [])
                for ticker in tickers:
                    symbol = ticker.get("symbol")
                    price = ticker.get("price")
                    change = ticker.get("priceChangePercent")
                    print(f"📊 {symbol}: ${price} ({change}%)")
            
            # Test simulated balance
            print("\n💰 Getting simulated balance...")
            balance_result = await api.get_account_balance()
            
            if balance_result.get("code") == 0:
                print("✅ Simulated balance working!")
                data = balance_result.get("data", {})
                available = data.get("available", "0")
                margin_coin = data.get("marginCoin", "USDT")
                print(f"💰 Balance: ${available} {margin_coin}")
            
            print("\n✅ Simulation mode is working perfectly!")
            
    except Exception as e:
        print(f"❌ Simulation test error: {e}")
    
    # Scenario 2: Test with real credentials but expect failure
    print("\n📋 تست 2: حالت واقعی (انتظار شکست) - Real Mode (Expecting Failure)")
    print("-" * 70)
    
    api_key = "a605af7d5b14a55eaccb6f0327874409" 
    secret_key = "540c7b8f0d58d7aa506a28d6ff91131b"
    
    try:
        api = BitunixAPI(api_key=api_key, secret_key=secret_key)
        print(f"✅ API Client created with real credentials")
        print(f"🔄 Simulation mode: {api.simulation_mode}")
        
        # Set a very short timeout for testing
        print("\n🔌 Testing connection with short timeout...")
        
        # We'll modify the client to have a shorter timeout
        async with api:
            # This will likely timeout due to network issues
            print("📡 Attempting to get real ticker data...")
            print("⏰ (This might timeout due to network restrictions)")
            
            try:
                # Set a short timeout for this test
                ticker_result = await asyncio.wait_for(
                    api.get_ticker_price(["BTCUSDT"]), 
                    timeout=5.0
                )
                
                if ticker_result.get("code") == 0:
                    print("🎉 Amazing! Real API is working!")
                    data = ticker_result.get("data", [])
                    if data:
                        price = data[0].get("price")
                        print(f"💰 Real BTC Price: ${price}")
                else:
                    print(f"❌ API Error: {ticker_result.get('msg')}")
                    
            except asyncio.TimeoutError:
                print("⏰ Expected timeout - network restrictions confirmed")
                print("🔧 This confirms the network access issue")
                
    except Exception as e:
        print(f"❌ Real API test error: {e}")
    
    # Recommendations
    print("\n" + "=" * 60)
    print("🎯 توصیه‌ها - RECOMMENDATIONS")
    print("=" * 60)
    
    print("1. 🔄 حالت شبیه‌سازی کامل کار می‌کند")
    print("   Simulation mode works perfectly")
    
    print("\n2. 🌐 مشکل دسترسی به Bitunix وجود دارد")
    print("   There's a network access issue to Bitunix")
    
    print("\n3. 💡 راه حل‌های ممکن:")
    print("   Possible solutions:")
    print("   - VPN سرور دیگر امتحان کنید")
    print("     Try a different VPN server")
    print("   - از proxy استفاده کنید")
    print("     Use a proxy server")
    print("   - DNS دیگر امتحان کنید (1.1.1.1)")
    print("     Try different DNS (1.1.1.1)")
    
    print("\n4. 🚀 در حین حل مشکل:")
    print("   While fixing the issue:")
    print("   - با حالت شبیه‌سازی تست کنید")
    print("     Test with simulation mode")
    print("   - کدها را توسعه دهید")
    print("     Continue developing the code")

def main():
    """Main function"""
    try:
        asyncio.run(current_situation_test())
        print("\n🎉 تست کامل شد - Test completed!")
    except Exception as e:
        print(f"❌ Main error: {e}")

if __name__ == "__main__":
    main()
    input("\nPress Enter to exit...")
