#!/usr/bin/env python3
"""
Test Bitunix API endpoints without authentication
"""

import requests
import json

def test_public_endpoints():
    """Test public API endpoints that don't require authentication"""
    
    base_urls = [
        "https://api.bitunix.com",
        "https://fapi.bitunix.com"
    ]
    
    public_endpoints = [
        "/api/v1/ping",
        "/api/v1/time", 
        "/api/v1/exchangeInfo",
        "/api/v1/ticker/24hr",
        "/api/v1/ticker/price",
        "/fapi/v1/ping",
        "/fapi/v1/time",
        "/fapi/v1/exchangeInfo"
    ]
    
    for base_url in base_urls:
        print(f"\n📡 Testing {base_url}")
        print("=" * 50)
        
        for endpoint in public_endpoints:
            url = f"{base_url}{endpoint}"
            print(f"\n🔍 GET {url}")
            
            try:
                response = requests.get(url, timeout=10)
                print(f"  Status: {response.status_code}")
                
                if response.status_code == 200:
                    try:
                        data = response.json()
                        print(f"  ✅ JSON Response: {json.dumps(data, indent=2)[:200]}...")
                    except:
                        print(f"  ✅ Text Response: {response.text[:200]}...")
                elif response.status_code == 404:
                    print(f"  ❌ Endpoint not found")
                else:
                    print(f"  ⚠️ Status {response.status_code}: {response.text[:100]}")
                    
            except requests.exceptions.Timeout:
                print(f"  ❌ Timeout")
            except Exception as e:
                print(f"  ❌ Error: {e}")

if __name__ == "__main__":
    test_public_endpoints()
