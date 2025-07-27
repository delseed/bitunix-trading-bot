#!/usr/bin/env python3
"""
Simple API connection test
"""

import sys
import os
sys.path.append('.')

from src.api.bitunix_client import BitunixAPI

def test_api_simple():
    """Test basic API functionality"""
    print("🧪 Testing Bitunix API Connection...")
    
    # Create API instance
    api = BitunixAPI()
    
    # Check if we can create instance
    print(f"✅ API instance created")
    print(f"Base URL: {api.base_url}")
    
    # Test basic connectivity (should work without credentials)
    print("\n🔍 Testing basic connectivity...")
    try:
        result = api._test_server_time()
        if result:
            print(f"✅ Server connectivity OK: {result}")
        else:
            print(f"❌ Server connectivity failed")
    except Exception as e:
        print(f"❌ Connectivity test failed: {e}")
    
    # Test with dummy credentials
    print("\n🔑 Testing with dummy credentials...")
    api.update_credentials("test_key", "test_secret")
    
    try:
        # This should fail but not crash
        balance = api.get_account_balance()
        print(f"Balance result (expected to fail): {balance}")
    except Exception as e:
        print(f"Expected auth failure: {e}")
    
    print("\n📋 API Methods available:")
    methods = [m for m in dir(api) if not m.startswith('_')]
    for method in methods:
        print(f"  - {method}")
    
    return True

if __name__ == "__main__":
    test_api_simple()
