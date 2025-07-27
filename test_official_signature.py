#!/usr/bin/env python3
"""
Test signature generation with official Bitunix example
"""
import hashlib

def test_signature_example():
    """Test signature using the official example from Bitunix documentation"""
    print('=== Testing Official Bitunix Signature Example ===')
    
    # Official example values from Bitunix documentation
    nonce = "123456"
    timestamp = "20241120123045"
    api_key = "yourApiKey"
    secret_key = "yourSecretKey"
    query_params = "id1uid200"
    body = '{"uid":"2899","arr":[{"id":1,"name":"maple"},{"id":2,"name":"lily"}]}'
    
    # Step 1: Create digest input
    digest_input = nonce + timestamp + api_key + query_params + body
    print(f"Digest input: {digest_input}")
    
    # Step 2: First SHA256
    digest = hashlib.sha256(digest_input.encode('utf-8')).hexdigest()
    print(f"Digest: {digest}")
    
    # Step 3: Create sign input
    sign_input = digest + secret_key
    print(f"Sign input: {sign_input}")
    
    # Step 4: Second SHA256
    signature = hashlib.sha256(sign_input.encode('utf-8')).hexdigest()
    print(f"Final signature: {signature}")
    
    print('\n=== Now Testing Our Implementation ===')
    
    try:
        from src.api.bitunix_client import BitunixAPI
        
        # Create API client with test credentials
        api = BitunixAPI(api_key=api_key, secret_key=secret_key)
        
        # Test our signature generation
        our_signature = api._generate_signature(nonce, timestamp, query_params, body)
        print(f"Our signature: {our_signature}")
        
        if our_signature == signature:
            print('✅ Signature generation matches official example!')
        else:
            print('❌ Signature does not match - implementation issue')
            
    except Exception as e:
        print(f'❌ Error testing our implementation: {e}')
    
    print('\n=== Testing with Real API ===')
    
    try:
        # Test with real API credentials
        real_api_key = 'a605af7d5b14a55eaccb6f0327874409'
        real_secret_key = '540c7b8f0d58d7aa506a28d6ff91131b'
        
        api = BitunixAPI(api_key=real_api_key, secret_key=real_secret_key)
        
        # Test balance call
        balance_result = api.sync_get_balance()
        
        print(f'Response code: {balance_result.get("code")}')
        print(f'Response message: {balance_result.get("msg")}')
        
        if balance_result.get('code') == 0:
            print('✅ Real API call successful!')
            data = balance_result.get('data', {})
            available = data.get('available', '0')
            print(f'Balance: {available} USDT')
        else:
            print(f'❌ Real API call failed: {balance_result.get("msg")}')
            
    except Exception as e:
        print(f'❌ Real API test error: {e}')

if __name__ == "__main__":
    test_signature_example()
