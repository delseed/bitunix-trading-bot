#!/usr/bin/env python3
"""
Final test of account balance with corrected signature
"""
import asyncio
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.api.bitunix_client import BitunixAPI

async def test_balance_final():
    """Test account balance with corrected signature"""
    print("=== Final Balance Test ===")
    
    # Your API credentials
    api_key = "a605af7d5b14a55eaccb6f0327874409"
    secret_key = "540c7b8f0d58d7aa506a28d6ff91131b"
    
    try:
        async with BitunixAPI(api_key=api_key, secret_key=secret_key) as api:
            print("✅ API client created")
            
            # Test connection first
            print("\n🔌 Testing connection...")
            connection_ok = await api.test_connection()
            
            if not connection_ok:
                print("❌ Connection failed!")
                return False
            
            print("✅ Connection successful!")
            
            # Get account balance
            print("\n💰 Getting account balance...")
            balance_result = await api.get_account_balance("USDT")
            
            print(f"📊 Balance Result: {balance_result}")
            
            if balance_result.get("code") == 0:
                data = balance_result.get("data", {})
                print("✅ Balance retrieved successfully!")
                print(f"💰 Available: {data.get('available', 'N/A')} USDT")
                print(f"🔒 Frozen: {data.get('frozen', 'N/A')} USDT")
                print(f"📊 Margin: {data.get('margin', 'N/A')} USDT")
                return True
            else:
                error_code = balance_result.get("code")
                error_msg = balance_result.get("msg")
                print(f"❌ Balance Error: Code={error_code}, Msg={error_msg}")
                
                if error_code == 10007:
                    print("🔍 Signature Error Details:")
                    print("- Check if API keys are correct")
                    print("- Check if account has USDT margin")
                    print("- Check if futures trading is enabled")
                    
                return False
                
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Main function"""
    print("🚀 Starting Final Balance Test...")
    
    try:
        success = asyncio.run(test_balance_final())
        
        if success:
            print("\n🎉 Success! Your account balance is accessible.")
        else:
            print("\n❌ Test failed. Check the error details above.")
            
    except Exception as e:
        print(f"❌ Main error: {e}")

if __name__ == "__main__":
    main()
    input("\nPress Enter to exit...")
