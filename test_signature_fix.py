#!/usr/bin/env python3
"""
Test fixed signature generation
"""
from src.api.bitunix_client import BitunixAPI

def test_signature():
    print('=== Testing Fixed Signature Generation ===')
    
    try:
        # Test with live API credentials
        api_key = 'a605af7d5b14a55eaccb6f0327874409'
        secret_key = '540c7b8f0d58d7aa506a28d6ff91131b'
        
        # Create API client
        api = BitunixAPI(api_key=api_key, secret_key=secret_key)
        
        print('✅ API client created')
        print(f'Mode: {"Live Trading" if not api.simulation_mode else "Simulation"}')
        
        # Test balance call (this requires authentication)
        print('\n💰 Testing account balance (requires valid signature)...')
        balance_result = api.sync_get_balance()
        
        print(f'Response code: {balance_result.get("code")}')
        print(f'Response message: {balance_result.get("msg")}')
        
        if balance_result.get('code') == 0:
            print('✅ Signature working! Authentication successful!')
            data = balance_result.get('data', {})
            available = data.get('available', '0')
            print(f'Balance: {available} USDT')
        elif balance_result.get('code') == 10007:
            print('❌ Still signature error - need to check API documentation')
        else:
            print(f'⚠️ Different error: {balance_result.get("msg")}')
            
    except Exception as e:
        print(f'❌ Test error: {e}')
        import traceback
        traceback.print_exc()

    print('\n=== Test Complete ===')

if __name__ == "__main__":
    test_signature()
