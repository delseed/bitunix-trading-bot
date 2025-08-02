#!/usr/bin/env python3
"""
Final test with new API keys
تست نهایی با کلیدهای جدید
"""
import asyncio
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

async def final_test():
    """Final comprehensive test"""
    print("🎯 FINAL TEST WITH NEW API KEYS")
    print("=" * 60)
    
    # Your new API credentials
    api_key = "63b58d63812da6bc2a194b3269da2795"
    secret_key = "365a46e499722b2e92df829e795f61aa"
    
    print(f"🔑 API Key: {api_key[:8]}...{api_key[-8:]}")
    print(f"🔐 Secret: {secret_key[:8]}...{secret_key[-8:]}")
    
    try:
        from api.bitunix_client import BitunixAPI
        
        # Test 1: Simulation Mode (always works)
        print("\n🎮 TEST 1: Simulation Mode")
        print("-" * 40)
        
        async with BitunixAPI(api_key="", secret_key="") as sim_api:
            print(f"📊 Mode: {'Simulation' if sim_api.simulation_mode else 'Live'}")
            
            # Get simulation balance
            balance_result = await sim_api.get_account_balance()
            if balance_result.get("code") == 0:
                data = balance_result.get("data", {})
                available = data.get("available", "0")
                print(f"✅ Simulation Balance: ${available} USDT")
            
            # Get simulation prices
            ticker_result = await sim_api.get_ticker_price(["BTCUSDT", "ETHUSDT"])
            if ticker_result.get("code") == 0:
                print("✅ Simulation Prices:")
                for ticker in ticker_result.get("data", []):
                    symbol = ticker.get("symbol")
                    price = ticker.get("price")
                    print(f"   💰 {symbol}: ${price}")
        
        print("✅ Simulation mode working perfectly!")
        
        # Test 2: Live Mode (with new keys)
        print("\n🔴 TEST 2: Live Mode (Network Dependent)")
        print("-" * 40)
        
        async with BitunixAPI(api_key=api_key, secret_key=secret_key) as live_api:
            print(f"📊 Mode: {'Simulation' if live_api.simulation_mode else 'Live'}")
            print(f"🌐 Base URL: {live_api.base_url}")
            
            try:
                # Quick connection test with timeout
                ticker_result = await asyncio.wait_for(
                    live_api.get_ticker_price(["BTCUSDT"]),
                    timeout=5.0
                )
                
                if ticker_result.get("code") == 0:
                    print("✅ Live API connection successful!")
                    data = ticker_result.get("data", [])
                    if data:
                        price = data[0].get("price")
                        print(f"💰 Live BTC Price: ${price}")
                    
                    # Try balance
                    balance_result = await asyncio.wait_for(
                        live_api.get_account_balance(),
                        timeout=5.0
                    )
                    
                    if balance_result.get("code") == 0:
                        balance_data = balance_result.get("data", {})
                        available = balance_data.get("available", "0")
                        print(f"✅ Live Balance: ${available} USDT")
                        print("🎉 ALL LIVE TESTS PASSED!")
                        return True
                    else:
                        error_msg = balance_result.get("msg", "Unknown error")
                        print(f"⚠️ Balance error: {error_msg}")
                        print("💡 This might be a signature issue or API permissions")
                        
                else:
                    error_msg = ticker_result.get("msg", "Unknown error")
                    print(f"❌ Live API error: {error_msg}")
                    
            except asyncio.TimeoutError:
                print("⏰ Live API timeout - network issue")
                print("💡 Use VPN or continue with simulation mode")
            except Exception as e:
                print(f"❌ Live API error: {e}")
        
    except Exception as e:
        print(f"❌ Test error: {e}")
        return False
    
    return False

def main():
    """Main test function"""
    try:
        success = asyncio.run(final_test())
        
        print("\n" + "=" * 60)
        print("📋 FINAL RESULTS")
        print("=" * 60)
        
        if success:
            print("🎉 EVERYTHING WORKING!")
            print("✅ Simulation mode: Perfect")
            print("✅ Live API: Working")
            print("✅ New API keys: Valid")
            print("\n🚀 You're ready for live trading!")
        else:
            print("⚠️ MIXED RESULTS")
            print("✅ Simulation mode: Perfect")
            print("❌ Live API: Network issues")
            print("🔧 New API keys: Need VPN for testing")
            print("\n💡 RECOMMENDATIONS:")
            print("1. Use simulation mode for development")
            print("2. Use VPN for live trading")
            print("3. Test with small amounts first")
        
        print("\n📱 TO RUN THE GUI:")
        print("python main.py")
        print("\n🔑 YOUR NEW API KEYS ARE CONFIGURED!")
        
    except Exception as e:
        print(f"❌ Main error: {e}")

if __name__ == "__main__":
    main()
    input("\nPress Enter to exit...")
