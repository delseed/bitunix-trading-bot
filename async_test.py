#!/usr/bin/env python3
"""
Async Test for Quick Price - تست async برای قیمت سریع
"""
import asyncio
import sys
import os

print("🚀 Starting async test...")

# Add src to path
src_path = os.path.join(os.path.dirname(__file__), 'src')
sys.path.insert(0, src_path)

async def test_async():
    """Test async functionality"""
    try:
        print("📦 Importing API client...")
        from api.bitunix_client import BitunixAPI
        print("✅ Import successful!")
        
        api_key = "a605af7d5b14a55eaccb6f0327874409"
        secret_key = "540c7b8f0d58d7aa506a28d6ff91131b"
        
        print("🔧 Creating async API client...")
        async with BitunixAPI(api_key=api_key, secret_key=secret_key) as api:
            print(f"✅ Async client created - Mode: {'Simulation' if api.simulation_mode else 'Live Trading'}")
            
            print("🔌 Testing connection...")
            success = await api.test_connection()
            
            if success:
                print("✅ Connection successful!")
                
                print("💰 Getting balance...")
                balance = await api.get_account_balance()
                print(f"💰 Balance result: {balance}")
                
                print("📈 Getting price...")
                price = await api.get_ticker_price(["BTCUSDT"])
                print(f"📈 Price result: {price}")
                
                return True
            else:
                print("❌ Connection failed!")
                return False
                
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Main function"""
    try:
        success = asyncio.run(test_async())
        
        if success:
            print("\n🎉 Async test successful!")
        else:
            print("\n❌ Async test failed!")
            
    except Exception as e:
        print(f"❌ Main error: {e}")

if __name__ == "__main__":
    main()
    input("Press Enter to exit...")
