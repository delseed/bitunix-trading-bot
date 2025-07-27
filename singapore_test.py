#!/usr/bin/env python3
"""
تست سریع Singapore VPN
Quick Singapore VPN test
"""
import asyncio
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.api.bitunix_client import BitunixAPI

async def singapore_test():
    """Test Singapore VPN quickly"""
    print("🇸🇬 Testing Singapore VPN Connection")
    print("=" * 40)
    
    api_key = "a605af7d5b14a55eaccb6f0327874409" 
    secret_key = "540c7b8f0d58d7aa506a28d6ff91131b"
    
    print("⚡ Quick test with 8 second timeout...")
    
    try:
        async with BitunixAPI(api_key=api_key, secret_key=secret_key) as api:
            try:
                # Test with longer timeout for Singapore
                result = await asyncio.wait_for(
                    api.get_ticker_price(["BTCUSDT"]), 
                    timeout=8.0
                )
                
                if result.get("code") == 0:
                    print("🎉 SUCCESS! Singapore VPN works perfectly!")
                    data = result.get("data", [])
                    if data:
                        price = data[0].get("price")
                        print(f"💰 Live BTC Price: ${price}")
                    
                    # Quick balance test
                    print("💰 Testing balance...")
                    balance_result = await asyncio.wait_for(
                        api.get_account_balance(), 
                        timeout=5.0
                    )
                    
                    if balance_result.get("code") == 0:
                        print("✅ Balance API working!")
                        print("🚀 READY FOR LIVE TRADING!")
                    
                    return True
                else:
                    print(f"❌ API Error: {result.get('msg')}")
                    return False
                    
            except asyncio.TimeoutError:
                print("⏰ Still timeout with Singapore")
                print("🔄 May need more time or different settings")
                return False
                
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def main():
    try:
        success = asyncio.run(singapore_test())
        
        if success:
            print("\n🎉 SINGAPORE VPN SUCCESS!")
            print("✅ Switch to live trading now!")
        else:
            print("\n🔧 Still working on connection...")
            print("💡 Singapore is good, may need patience")
            
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()
    input("\nPress Enter to exit...")
