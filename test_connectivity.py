#!/usr/bin/env python3
"""
Test connectivity to different Bitunix URLs
"""

import requests
import time

def test_connectivity():
    """Test basic connectivity to Bitunix URLs"""
    urls = [
        "https://api.bitunix.com",
        "https://fapi.bitunix.com", 
        "https://www.bitunix.com",
        "https://bitunix.com"
    ]
    
    for url in urls:
        print(f"\n🔍 Testing: {url}")
        try:
            start_time = time.time()
            response = requests.get(url, timeout=10)
            end_time = time.time()
            
            print(f"  Status: {response.status_code}")
            print(f"  Time: {end_time - start_time:.2f}s")
            
            if response.headers:
                server = response.headers.get('server', 'Unknown')
                print(f"  Server: {server}")
                
            if response.status_code in [200, 301, 302, 404]:
                print(f"  ✅ Server reachable")
            else:
                print(f"  ⚠️ Unusual status code")
                
        except requests.exceptions.Timeout:
            print(f"  ❌ Timeout (10s)")
        except requests.exceptions.ConnectionError as e:
            print(f"  ❌ Connection failed: {e}")
        except Exception as e:
            print(f"  ❌ Error: {e}")

if __name__ == "__main__":
    test_connectivity()
