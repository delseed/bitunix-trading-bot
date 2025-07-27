"""
Simple API test without complex imports
"""
import requests
import hashlib
import hmac
import time
import json
import uuid

def test_bitunix_direct():
    print("=== Direct Bitunix API Test ===")
    
    api_key = "513861de8594cc3f7d87a1a6eb79db19"
    secret_key = "7be82290441113bc439f0544bfd22ce98d"
    base_url = "https://fapi.bitunix.com"
    
    # Generate signature
    nonce = str(uuid.uuid4()).replace('-', '')[:32]
    timestamp = str(int(time.time() * 1000))
    
    # For account balance
    query_params = "marginCoinUSDT"
    
    digest_input = nonce + timestamp + api_key + query_params
    digest = hashlib.sha256(digest_input.encode()).hexdigest()
    sign_input = digest + secret_key
    signature = hashlib.sha256(sign_input.encode()).hexdigest()
    
    headers = {
        'api-key': api_key,
        'nonce': nonce,
        'timestamp': timestamp,
        'sign': signature,
        'Content-Type': 'application/json'
    }
    
    # Test balance
    print("\n1. Testing Balance:")
    url = f"{base_url}/api/v1/futures/account?marginCoin=USDT"
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        print(f"Status: {response.status_code}")
        print(f"Response: {response.text}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"Parsed JSON: {json.dumps(data, indent=2)}")
        
    except Exception as e:
        print(f"Error: {e}")
    
    # Test ticker
    print("\n2. Testing Ticker (no auth):")
    ticker_url = f"{base_url}/api/v1/futures/ticker/24hr?symbol=BTCUSDT"
    
    try:
        response = requests.get(ticker_url, timeout=10)
        print(f"Status: {response.status_code}")
        print(f"Response: {response.text}")
        
    except Exception as e:
        print(f"Error: {e}")

if __name__ == '__main__':
    test_bitunix_direct()
