#!/usr/bin/env python3
import asyncio
import sys
import os

# Add the src directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from api.bitunix_client import BitunixClient

async def test_connection():
    """Test connection with real API credentials"""
    
    # Your API credentials
    api_key = "a605af7d5b14a55eaccb6f0327874409"
    secret_key = "540c7b8f0d58d7aa506a28d6ff91131b"
    
    print("🔍 Testing API connection...")
    
    # Create client with credentials
    async with BitunixClient(api_key=api_key, secret_key=secret_key) as client:
        print(f"📡 Client created - Simulation mode: {client.simulation_mode}")
        
        # Test connection
        print("🔌 Testing connection...")
        success = await client.test_connection()
        
        if success:
            print("✅ Connection test passed!")
            
            # Test balance
            print("💰 Testing balance retrieval...")
            balance_result = await client.get_account_balance()
            print(f"Balance result: {balance_result}")
            
        else:
            print("❌ Connection test failed!")
            
        return success

if __name__ == "__main__":
    try:
        result = asyncio.run(test_connection())
        print(f"\n🏁 Final result: {'SUCCESS' if result else 'FAILED'}")
    except Exception as e:
        print(f"❌ Test error: {e}")
        import traceback
        traceback.print_exc()
