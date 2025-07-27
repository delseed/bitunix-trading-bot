#!/usr/bin/env python3
"""
Test correct query parameter formatting for Bitunix signature
"""
import hashlib
import time
import random
import string

def test_query_format():
    """Test different query parameter formats"""
    
    # Your API credentials
    api_key = "a605af7d5b14a55eaccb6f0327874409"
    secret_key = "540c7b8f0d58d7aa506a28d6ff91131b"
    
    nonce = "abcd1234efgh5678ijkl9012mnop3456"
    timestamp = str(int(time.time() * 1000))
    
    params = {"marginCoin": "USDT"}
    
    print("=== Testing Query Parameter Formats ===")
    print(f"Parameters: {params}")
    print()
    
    # Method 1: key=value format (URL encoded style)
    query_1 = "marginCoin=USDT"
    digest_input_1 = nonce + timestamp + api_key + query_1 + ""
    digest_1 = hashlib.sha256(digest_input_1.encode('utf-8')).hexdigest()
    signature_1 = hashlib.sha256((digest_1 + secret_key).encode('utf-8')).hexdigest()
    
    print("Method 1 (key=value):")
    print(f"Query: {query_1}")
    print(f"Digest input: {digest_input_1}")
    print(f"Signature: {signature_1}")
    print()
    
    # Method 2: keyvalue format (no equals, no ampersand)
    query_2 = "marginCoinUSDT"
    digest_input_2 = nonce + timestamp + api_key + query_2 + ""
    digest_2 = hashlib.sha256(digest_input_2.encode('utf-8')).hexdigest()
    signature_2 = hashlib.sha256((digest_2 + secret_key).encode('utf-8')).hexdigest()
    
    print("Method 2 (keyvalue):")
    print(f"Query: {query_2}")
    print(f"Digest input: {digest_input_2}")
    print(f"Signature: {signature_2}")
    print()
    
    # Method 3: Based on official example "id1uid200"
    # This suggests key1+value1+key2+value2 format
    sorted_params = sorted(params.items())
    query_3 = ""
    for key, value in sorted_params:
        query_3 += f"{key}{value}"
    
    digest_input_3 = nonce + timestamp + api_key + query_3 + ""
    digest_3 = hashlib.sha256(digest_input_3.encode('utf-8')).hexdigest()
    signature_3 = hashlib.sha256((digest_3 + secret_key).encode('utf-8')).hexdigest()
    
    print("Method 3 (official example style - keyvalue concatenated):")
    print(f"Query: {query_3}")
    print(f"Digest input: {digest_input_3}")
    print(f"Signature: {signature_3}")
    print()
    
    # Compare with official example
    print("=== Official Example for Reference ===")
    official_query = "id1uid200"
    print(f"Official query format: {official_query}")
    print("This suggests: id + 1 + uid + 200 = key1 + value1 + key2 + value2")
    
    return signature_3  # Return the most likely correct signature

if __name__ == "__main__":
    test_query_format()
