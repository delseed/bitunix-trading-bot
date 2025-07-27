#!/usr/bin/env python3
"""
Simple HTTP test for Bitunix API
"""
import requests

def test_basic_connection():
    """Test basic HTTP connection to Bitunix"""
    print("=== Basic HTTP Test for Bitunix ===")
    
    urls_to_test = [
        "https://api.bitunix.com",
        "https://open-api.bitunix.com", 
        "https://api-cloud.bitunix.com",
        "https://openapi.bitunix.com",
        "https://www.bitunix.com"
    ]
    
    for url in urls_to_test:
        print(f"\n🔍 Testing: {url}")
        try:
            response = requests.get(url, timeout=10)
            print(f"  Status: {response.status_code}")
            print(f"  Headers: {dict(list(response.headers.items())[:3])}")
            
            if response.status_code == 200:
                print(f"  ✅ Connection successful!")
                try:
                    data = response.json()
                    print(f"  JSON Response: {str(data)[:100]}...")
                except:
                    print(f"  Text Response: {response.text[:100]}...")
            else:
                print(f"  ⚠️ Status {response.status_code}")
                
        except requests.exceptions.Timeout:
            print(f"  ❌ Timeout after 10 seconds")
        except requests.exceptions.ConnectionError:
            print(f"  ❌ Connection error - URL may be wrong")
        except Exception as e:
            print(f"  ❌ Error: {e}")
    
    print("\n=== Test Complete ===")

if __name__ == "__main__":
    test_basic_connection()
    input("\nPress Enter to exit...")
