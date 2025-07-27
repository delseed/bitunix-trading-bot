#!/usr/bin/env python3
"""
Test synchronous API wrapper methods
"""
from src.api.bitunix_client import BitunixAPI

def test_sync_api():
    print('=== Testing Fixed API Connection ===')
    
    try:
        # Test with live API credentials
        api_key = 'a605af7d5b14a55eaccb6f0327874409'
        secret_key = '540c7b8f0d58d7aa506a28d6ff91131b'
        
        # Create API client
        api = BitunixAPI(api_key=api_key, secret_key=secret_key)
        
        print('✅ API client created')
        print(f'Mode: {"Simulation" if api.simulation_mode else "Live Trading"}')
        
        # Test synchronous connection
        print('\n🔌 Testing synchronous connection...')
        success = api.sync_test_connection()
        
        if success:
            print('✅ Connection successful!')
            
            # Test synchronous balance
            print('\n💰 Testing synchronous balance...')
            balance_result = api.sync_get_balance()
            
            if balance_result.get('code') == 0:
                data = balance_result.get('data', {})
                available = data.get('available', '0')
                margin_coin = data.get('marginCoin', 'USDT')
                print(f'✅ Balance: {available} {margin_coin}')
            else:
                msg = balance_result.get('msg', 'Unknown error')
                print(f'⚠️ Balance limited: {msg}')
                
            # Test synchronous price
            print('\n📈 Testing synchronous price...')
            price_result = api.sync_get_ticker_price(['BTCUSDT'])
            
            if price_result.get('code') == 0:
                tickers = price_result.get('data', [])
                if tickers:
                    price = tickers[0].get('lastPrice', '0')
                    print(f'✅ BTCUSDT Price: ${price}')
            else:
                msg = price_result.get('msg', 'Unknown error')
                print(f'❌ Price error: {msg}')
                
        else:
            print('❌ Connection failed!')
            
    except Exception as e:
        print(f'❌ Test error: {e}')
        import traceback
        traceback.print_exc()

    print('\n=== Test Complete ===')

if __name__ == "__main__":
    test_sync_api()
