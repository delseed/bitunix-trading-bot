#!/usr/bin/env python3
"""
Quick API connection test for Bitunix
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.api.bitunix_client import BitunixAPI

def test_connection():
    """Test API connection with provided credentials"""
    print("=== Bitunix API Connection Test ===")
    
    # Your NEW API credentials 
    api_key = "513861de8594cc3f7d87a1a6eb79db19"
    secret_key = "7be829044113bc439f064ebfd22ce98d"
    
    print(f"API Key: {api_key}")
    print(f"Secret Key: {secret_key[:10]}...")
    print()
    
    # Initialize API client
    api = BitunixAPI()
    api.update_credentials(api_key, secret_key)
    
    # Test connection
    print("Testing API connection...")
    success = api.test_connection()
    
    if success:
        print("✅ API connection successful!")
        
        # Try to get account balance
        try:
            print("\nTesting account balance...")
            balance = api.get_account_balance()
            print(f"Account Balance: {balance}")
        except Exception as e:
            print(f"❌ Account balance failed: {e}")
            
        # Try to get position info
        try:
            print("\nTesting position info for BTCUSDT...")
            positions = api.get_position_info("BTCUSDT")
            print(f"Position Info: {positions}")
        except Exception as e:
            print(f"❌ Position info failed: {e}")
            
    else:
        print("❌ API connection failed!")
    
    print("\n=== Test Complete ===")

if __name__ == "__main__":
    try:
        test_connection()
    except Exception as e:
        print(f"Test error: {e}")
    
    input("\nPress Enter to exit...")
