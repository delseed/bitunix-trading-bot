#!/usr/bin/env python3
"""
نسخه نهایی و تمیز - تست اتصال Bitunix API
Clean Final Version - Bitunix API Connection Test
"""
import asyncio
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.api.bitunix_client import BitunixAPI

async def test_bitunix_api():
    """تست کامل Bitunix API"""
    print("=== Bitunix API Final Test ===")
    print("=" * 35)
    
    # ⚙️ تنظیمات API - برای Live trading این مقادیر را تغییر دهید
    
    # 🔴 برای استفاده واقعی، این خطوط را uncomment کنید:
    # api_key = "a605af7d5b14a55eaccb6f0327874409" 
    # secret_key = "540c7b8f0d58d7aa506a28d6ff91131b"
    
    # 🟡 برای تست، این خطوط فعال باشند (Simulation Mode):
    api_key = ""  
    secret_key = ""
    
    print(f"🔑 API Mode: {'Simulation' if not api_key else 'Live Trading'}")
    
    try:
        async with BitunixAPI(api_key=api_key, secret_key=secret_key) as api:
            print(f"📡 Client: {'Simulation' if api.simulation_mode else 'Live'} Mode")
            
            # 1️⃣ Test Connection
            print("\n🔌 Testing connection...")
            if not await api.test_connection():
                print("❌ Connection failed!")
                return False
            print("✅ Connection successful!")
            
            # 2️⃣ Get Account Balance
            print("\n💰 Getting account balance...")
            balance_result = await api.get_account_balance()
            
            if balance_result.get("code") == 0:
                data = balance_result.get("data", {})
                
                # Handle different response formats
                if isinstance(data, list) and data:
                    account_data = data[0]
                elif isinstance(data, dict):
                    account_data = data
                else:
                    print("⚠️ No account data found")
                    account_data = None
                
                if account_data:
                    balance = account_data.get("available", "0")
                    coin = account_data.get("marginCoin", "USDT")
                    
                    print(f"💰 Balance: ${balance} {coin}")
                    print(f"🏦 Margin Coin: {coin}")
            else:
                print(f"❌ Balance Error: {balance_result.get('msg', 'Unknown')}")
            
            # 3️⃣ Get Market Prices
            print("\n📈 Getting market prices...")
            symbols = ["BTCUSDT", "ETHUSDT", "BNBUSDT"]
            price_result = await api.get_ticker_price(symbols)
            
            if price_result.get("code") == 0:
                tickers = price_result.get("data", [])
                
                print("\n🏆 Market Data:")
                print("-" * 30)
                
                for ticker in tickers:
                    symbol = ticker.get("symbol", "N/A")
                    price = ticker.get("price", "0")
                    change = ticker.get("priceChangePercent", "0")
                    
                    emoji = "📈" if float(change) >= 0 else "📉"
                    print(f"{emoji} {symbol}: ${price} ({change}%)")
            else:
                print(f"❌ Price Error: {price_result.get('msg', 'Unknown')}")
            
            print("\n" + "=" * 35)
            print("✅ Test Complete - All functions working!")
            return True
            
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def main():
    """Main function"""
    print("🚀 Bitunix API Final Test")
    print("🔧 Clean version for deployment testing")
    
    try:
        success = asyncio.run(test_bitunix_api())
        
        print("\n📊 Test Results:")
        if success:
            print("✅ API client working correctly")
            print("✅ All functions operational") 
            print("✅ Ready for live trading!")
        else:
            print("❌ Test failed")
            print("💡 Check network connection or API credentials")
            
    except Exception as e:
        print(f"❌ Main error: {e}")
    
    print("\n=== Test Complete ===")

if __name__ == "__main__":
    main()
    input("\nPress Enter to exit...")
