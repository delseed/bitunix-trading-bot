#!/usr/bin/env python3
"""
Test just the signature without full API call
"""
import hashlib
import time
import random
import string
import requests
import json

def test_manual_request():
    """Test manual HTTP request to Bitunix API"""
    
    # Your API credentials
    api_key = "a605af7d5b14a55eaccb6f0327874409"
    secret_key = "540c7b8f0d58d7aa506a28d6ff91131b"
    
    # Generate nonce and timestamp
    timestamp = str(int(time.time() * 1000))
    nonce = ''.join(random.choices(string.ascii_letters + string.digits, k=32))
    
    # Request details
    url = "https://fapi.bitunix.com/api/v1/futures/account"
    params = {"marginCoin": "USDT"}
    
    # Create query string for signature (not URL encoded)
    query_params = "marginCoinUSDT"  # key + value format
    body = ""
    
    # Generate signature
    digest_input = nonce + timestamp + api_key + query_params + body
    digest = hashlib.sha256(digest_input.encode('utf-8')).hexdigest()
    signature = hashlib.sha256((digest + secret_key).encode('utf-8')).hexdigest()
    
    # Headers
    headers = {
        'api-key': api_key,
        'nonce': nonce,
        'timestamp': timestamp,
        'sign': signature,
        'Content-Type': 'application/json',
        'User-Agent': 'CryptoScalper-AI/1.0'
    }
    
    print("=== Manual API Request Test ===")
    print(f"URL: {url}")
    print(f"Params: {params}")
    print(f"Query for signature: {query_params}")
    print(f"Nonce: {nonce}")
    print(f"Timestamp: {timestamp}")
    print(f"Signature: {signature}")
    print()
    
    try:
        # Make the request with a short timeout
        response = requests.get(url, params=params, headers=headers, timeout=5)
        
        print(f"Status Code: {response.status_code}")
        print(f"Response Headers: {dict(response.headers)}")
        print(f"Response Text: {response.text}")
        
        if response.status_code == 200:
            try:
                data = response.json()
                print(f"✅ Success! Response: {json.dumps(data, indent=2)}")
                return True
            except json.JSONDecodeError:
                print("❌ Invalid JSON response")
                return False
        else:
            print(f"❌ HTTP Error: {response.status_code}")
            return False
            
    except requests.Timeout:
        print("❌ Request timeout")
        return False
    except requests.RequestException as e:
        print(f"❌ Request error: {e}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

if __name__ == "__main__":
    test_manual_request()
