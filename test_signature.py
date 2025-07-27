#!/usr/bin/env python3
"""
Test Bitunix signature generation according to official documentation
"""
import hashlib

def test_signature():
    """Test signature generation with official example"""
    print("=== Bitunix Signature Test ===")
    
    # Example from documentation
    nonce = "123456"
    timestamp = "20241120123045"
    api_key = "yourApiKey"
    secret_key = "yourSecretKey"
    query_params = "id1uid200"  # For GET requests
    body = '{"uid":"2899","arr":[{"id":1,"name":"maple"},{"id":2,"name":"lily"}]}'  # For POST requests
    
    print(f"Input parameters:")
    print(f"  nonce: {nonce}")
    print(f"  timestamp: {timestamp}")
    print(f"  api_key: {api_key}")
    print(f"  secret_key: {secret_key}")
    print(f"  query_params: {query_params}")
    print(f"  body: {body}")
    
    # Step 1: Create digest
    digest_input = nonce + timestamp + api_key + query_params + body
    digest = hashlib.sha256(digest_input.encode('utf-8')).hexdigest()
    
    # Step 2: Create signature
    sign_input = digest + secret_key
    signature = hashlib.sha256(sign_input.encode('utf-8')).hexdigest()
    
    print(f"\nSignature generation:")
    print(f"  digest_input: {digest_input}")
    print(f"  digest: {digest}")
    print(f"  sign_input: {sign_input}")
    print(f"  signature: {signature}")
    
    # Now test with our actual API keys
    print(f"\n=== Testing with your API keys ===")
    
    # Your actual credentials
    api_key = "513861de8594cc3f7d87a1a6eb79db19"
    secret_key = "7be829044113bc439f064ebfd22ce98d"
    nonce = "abcd1234567890efghij1234567890kl"  # 32 chars
    timestamp = "1640995200000"  # Example timestamp
    query_params = "marginCoinUSDT"  # For account endpoint
    body = ""  # GET request has no body
    
    print(f"Real API test:")
    print(f"  api_key: {api_key}")
    print(f"  secret_key: {secret_key[:10]}...")
    print(f"  nonce: {nonce}")
    print(f"  timestamp: {timestamp}")
    print(f"  query_params: {query_params}")
    print(f"  body: {body}")
    
    # Generate signature for real request
    digest_input = nonce + timestamp + api_key + query_params + body
    digest = hashlib.sha256(digest_input.encode('utf-8')).hexdigest()
    sign_input = digest + secret_key
    signature = hashlib.sha256(sign_input.encode('utf-8')).hexdigest()
    
    print(f"\nReal signature:")
    print(f"  digest_input: {digest_input}")
    print(f"  digest: {digest}")
    print(f"  signature: {signature}")
    
    print(f"\n=== Test Complete ===")

if __name__ == "__main__":
    test_signature()
    input("\nPress Enter to exit...")
