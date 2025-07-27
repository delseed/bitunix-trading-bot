#!/usr/bin/env python3
"""
تست HTTP ساده با requests
Simple HTTP test with requests library
"""
import requests
import time
import json

def simple_http_test():
    """Simple HTTP test using requests"""
    print("=== Simple Requests Test ===")
    
    try:
        url = "https://fapi.bitunix.com/api/v1/futures/market/tickers"
        params = {"symbols": "BTCUSDT"}
        
        print(f"📡 Testing: {url}")
        print(f"📋 Params: {params}")
        
        # Test with different timeout values
        for timeout_val in [5, 10, 30]:
            print(f"\n⏱️  Testing with {timeout_val}s timeout...")
            
            try:
                start_time = time.time()
                
                response = requests.get(
                    url, 
                    params=params, 
                    timeout=timeout_val,
                    verify=True  # SSL verification on
                )
                
                end_time = time.time()
                
                print(f"✅ Response received in {(end_time - start_time)*1000:.2f}ms")
                print(f"📊 Status Code: {response.status_code}")
                print(f"📄 Content Length: {len(response.text)}")
                
                if response.status_code == 200:
                    try:
                        data = response.json()
                        print(f"✅ JSON Response: Code={data.get('code')}, Message={data.get('msg')}")
                        
                        if data.get('code') == 0:
                            tickers = data.get('data', [])
                            if tickers:
                                print(f"💰 BTC Price: ${tickers[0].get('price', 'N/A')}")
                            print("🎉 SUCCESS: API working perfectly!")
                            return True
                        else:
                            print(f"❌ API Error: {data}")
                    except json.JSONDecodeError:
                        print(f"❌ Invalid JSON response: {response.text[:200]}")
                else:
                    print(f"❌ HTTP Error: {response.status_code}")
                    print(f"❌ Response: {response.text[:200]}")
                
                break  # Success, no need to try other timeouts
                
            except requests.exceptions.Timeout:
                print(f"⏰ Timeout after {timeout_val}s")
                continue
            except requests.exceptions.ConnectionError as e:
                print(f"🔌 Connection Error: {e}")
                break
            except requests.exceptions.SSLError as e:
                print(f"🔒 SSL Error: {e}")
                break
            except Exception as e:
                print(f"❌ Error: {e}")
                break
        
        return False
        
    except Exception as e:
        print(f"❌ General error: {e}")
        return False

def test_with_no_ssl():
    """Test without SSL verification"""
    print("\n=== Test Without SSL Verification ===")
    
    try:
        import urllib3
        urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
        
        url = "https://fapi.bitunix.com/api/v1/futures/market/tickers"
        params = {"symbols": "BTCUSDT"}
        
        print(f"📡 Testing without SSL verification...")
        
        response = requests.get(
            url, 
            params=params, 
            timeout=10,
            verify=False  # SSL verification off
        )
        
        print(f"📊 Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Success: Code={data.get('code')}")
            return True
        else:
            print(f"❌ Error: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def main():
    """Main function"""
    print("🚀 Testing Bitunix API with requests library...")
    
    # Test 1: Normal requests
    success1 = simple_http_test()
    
    # Test 2: Without SSL verification
    success2 = test_with_no_ssl()
    
    print("\n" + "="*50)
    print("📋 TEST RESULTS")
    print("="*50)
    print(f"🔒 With SSL: {'✅ SUCCESS' if success1 else '❌ FAILED'}")
    print(f"🔓 Without SSL: {'✅ SUCCESS' if success2 else '❌ FAILED'}")
    
    if success1 or success2:
        print("\n🎉 BITUNIX API IS ACCESSIBLE!")
        print("🔧 The issue is in our aiohttp client configuration")
    else:
        print("\n❌ BITUNIX API NOT ACCESSIBLE")
        print("🔧 Network or VPN configuration issue")

if __name__ == "__main__":
    main()
    input("\nPress Enter to exit...")
