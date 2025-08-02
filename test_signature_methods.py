#!/usr/bin/env python3
"""
Test different signature methods with new API keys
"""
import asyncio
import aiohttp
import hashlib
import hmac
import time
import random
import string
import json

async def test_signature_method(method_name, signature_func):
    """Test a specific signature method"""
    print(f"\n🔧 Testing {method_name}...")
    
    # API credentials
    api_key = "63b58d63812da6bc2a194b3269da2795"
    secret_key = "365a46e499722b2e92df829e795f61aa"
    
    # Generate headers
    timestamp = str(int(time.time() * 1000))
    nonce = ''.join(random.choices(string.ascii_letters + string.digits, k=32))
    
    # Parameters for balance request
    params = {"marginCoin": "USDT"}
    query_params = "marginCoin=USDT"
    body = ""
    
    # Generate signature using the provided method
    signature = signature_func(nonce, timestamp, api_key, query_params, body, secret_key)
    
    headers = {
        'api-key': api_key,
        'nonce': nonce,
        'timestamp': timestamp,
        'sign': signature,
        'Content-Type': 'application/json',
        'User-Agent': 'CryptoScalper-AI/1.0'
    }
    
    url = "https://fapi.bitunix.com/api/v1/futures/account"
    
    try:
        timeout = aiohttp.ClientTimeout(total=10)
        async with aiohttp.ClientSession(timeout=timeout) as session:
            async with session.get(url, params=params, headers=headers) as response:
                response_text = await response.text()
                result = json.loads(response_text) if response_text else {}
                
                code = result.get("code")
                msg = result.get("msg", "Unknown")
                
                if code == 0:
                    print(f"✅ {method_name}: SUCCESS!")
                    data = result.get("data", {})
                    available = data.get("available", "0")
                    print(f"💰 Balance: ${available} USDT")
                    return True
                else:
                    print(f"❌ {method_name}: Code={code}, Msg={msg}")
                    return False
                    
    except Exception as e:
        print(f"❌ {method_name}: Error={e}")
        return False

# Signature methods to test
def method1_double_sha256(nonce, timestamp, api_key, query_params, body, secret_key):
    """Double SHA256 - Current implementation"""
    digest_input = nonce + timestamp + api_key + query_params + body
    digest = hashlib.sha256(digest_input.encode('utf-8')).hexdigest()
    sign_input = digest + secret_key
    return hashlib.sha256(sign_input.encode('utf-8')).hexdigest()

def method2_single_sha256(nonce, timestamp, api_key, query_params, body, secret_key):
    """Single SHA256"""
    sign_input = nonce + timestamp + api_key + query_params + body + secret_key
    return hashlib.sha256(sign_input.encode('utf-8')).hexdigest()

def method3_hmac_sha256(nonce, timestamp, api_key, query_params, body, secret_key):
    """HMAC-SHA256"""
    sign_input = nonce + timestamp + api_key + query_params + body
    return hmac.new(secret_key.encode('utf-8'), sign_input.encode('utf-8'), hashlib.sha256).hexdigest()

def method4_bitunix_official(nonce, timestamp, api_key, query_params, body, secret_key):
    """Try official Bitunix format from docs"""
    # Method from official docs: sign = SHA256(nonce + timestamp + queryString + body + secretKey)
    sign_input = nonce + timestamp + query_params + body + secret_key
    return hashlib.sha256(sign_input.encode('utf-8')).hexdigest()

async def main():
    """Test all signature methods"""
    print("🚀 Testing All Signature Methods with New API Keys")
    print("=" * 60)
    
    methods = [
        ("Double SHA256 (Current)", method1_double_sha256),
        ("Single SHA256", method2_single_sha256),
        ("HMAC-SHA256", method3_hmac_sha256),
        ("Bitunix Official Format", method4_bitunix_official),
    ]
    
    for method_name, method_func in methods:
        success = await test_signature_method(method_name, method_func)
        if success:
            print(f"🎉 FOUND WORKING METHOD: {method_name}")
            break
        await asyncio.sleep(1)  # Small delay between tests
    
    print("\n📋 Test completed")

if __name__ == "__main__":
    asyncio.run(main())
    input("\nPress Enter to exit...")
