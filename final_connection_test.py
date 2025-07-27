#!/usr/bin/env python3
import asyncio
import sys
import os

# Add the src directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

async def test_async_connection():
    """Test async connection with proper error handling"""
    from api.bitunix_client import BitunixAPI
    
    # Your API credentials
    api_key = "a605af7d5b14a55eaccb6f0327874409"
    secret_key = "540c7b8f0d58d7aa506a28d6ff91131b"
    
    print("🔍 Creating API client...")
    
    async with BitunixAPI(api_key=api_key, secret_key=secret_key) as client:
        print(f"📡 Client created - Simulation mode: {client.simulation_mode}")
        
        # Test connection
        print("🔌 Testing connection...")
        success = await client.test_connection()
        
        if success:
            print("✅ Connection test PASSED!")
            
            # Test balance
            print("💰 Testing balance retrieval...")
            balance_result = await client.get_account_balance()
            print(f"📊 Balance result: {balance_result}")
            
            if balance_result.get("code") == 0:
                data = balance_result.get("data", {})
                available = data.get("available", "N/A")
                margin_coin = data.get("marginCoin", "USDT")
                print(f"✅ Account balance: {available} {margin_coin}")
            else:
                print(f"⚠️ Balance error: {balance_result.get('msg')}")
                
        else:
            print("❌ Connection test FAILED!")
            
        return success

def main():
    """Main function with proper error handling"""
    try:
        print("🚀 Starting connection test...")
        result = asyncio.run(test_async_connection())
        print(f"\n🏁 Final result: {'SUCCESS ✅' if result else 'FAILED ❌'}")
        return result
    except Exception as e:
        print(f"❌ Test error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
