#!/usr/bin/env python3
"""
Test signature with different formats
"""
from src.api.bitunix_client import BitunixAPI

def test_both_endpoints():
    print('=== Testing Public vs Private Endpoints ===')
    
    try:
        # Test with live API credentials
        api_key = 'a605af7d5b14a55eaccb6f0327874409'
        secret_key = '540c7b8f0d58d7aa506a28d6ff91131b'
        
        # Create API client
        api = BitunixAPI(api_key=api_key, secret_key=secret_key)
        
        print('✅ API client created')
        print(f'Mode: {"Live Trading" if not api.simulation_mode else "Simulation"}')
        
        # Test 1: Public endpoint (ticker price - no signature needed)
        print('\n📈 Testing public endpoint (ticker price)...')
        ticker_result = api.sync_get_ticker_price(['BTCUSDT'])
        
        print(f'Ticker response code: {ticker_result.get("code")}')
        print(f'Ticker response message: {ticker_result.get("msg")}')
        
        if ticker_result.get('code') == 0:
            print('✅ Public endpoint working!')
            tickers = ticker_result.get('data', [])
            if tickers:
                price = tickers[0].get('lastPrice', '0')
                print(f'BTCUSDT Price: ${price}')
        else:
            print(f'❌ Public endpoint failed: {ticker_result.get("msg")}')
        
        # Test 2: Private endpoint (account balance - signature required)
        print('\n💰 Testing private endpoint (account balance)...')
        balance_result = api.sync_get_balance()
        
        print(f'Balance response code: {balance_result.get("code")}')
        print(f'Balance response message: {balance_result.get("msg")}')
        
        if balance_result.get('code') == 0:
            print('✅ Private endpoint working! Signature is correct!')
            data = balance_result.get('data', {})
            available = data.get('available', '0')
            print(f'Balance: {available} USDT')
        elif balance_result.get('code') == 10007:
            print('❌ Signature error - still need to fix signature format')
        elif balance_result.get('code') == 10010:
            print('⚠️ API key invalid or restricted')
        elif balance_result.get('code') == 10011:
            print('⚠️ API key does not have required permissions')
        else:
            print(f'⚠️ Other error: {balance_result.get("msg")}')
            
    except Exception as e:
        print(f'❌ Test error: {e}')
        import traceback
        traceback.print_exc()

    print('\n=== Test Complete ===')

if __name__ == "__main__":
    test_both_endpoints()
