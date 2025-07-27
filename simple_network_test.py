#!/usr/bin/env python3
"""
تست ساده شبکه برای LBank
"""
import socket
import requests

def test_dns_and_connection():
    """Test DNS resolution and basic connection"""
    print("=== Network Diagnostic Test ===")
    print("=" * 35)
    
    # Test 1: DNS Resolution
    try:
        print("🔍 Testing DNS resolution...")
        ip = socket.gethostbyname('api.lbkex.net')
        print(f"✅ DNS OK: api.lbkex.net -> {ip}")
    except Exception as e:
        print(f"❌ DNS Failed: {e}")
        return False
    
    # Test 2: Basic HTTP connection
    try:
        print("\n🌐 Testing HTTP connection...")
        response = requests.get('https://api.lbkex.net/v2/ticker.do?symbol=btc_usdt', timeout=10)
        print(f"✅ HTTP OK: Status {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"📊 API Response: {data}")
            return True
        else:
            print(f"❌ HTTP Error: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ HTTP Failed: {e}")
        return False

def test_bitunix_simple():
    """Test Bitunix connection"""
    print("\n=== Bitunix Connection Test ===")
    try:
        print("🔍 Testing Bitunix DNS...")
        ip = socket.gethostbyname('fapi.bitunix.com')
        print(f"✅ DNS OK: fapi.bitunix.com -> {ip}")
        
        print("🌐 Testing Bitunix HTTP...")
        response = requests.get('https://fapi.bitunix.com/api/v1/futures/market/tickers?symbols=BTCUSDT', timeout=10)
        print(f"✅ HTTP OK: Status {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"📊 Bitunix Response: {data}")
            return True
            
    except Exception as e:
        print(f"❌ Bitunix Failed: {e}")
        return False

def main():
    """Main test function"""
    print("🚀 Starting Network Diagnostic...")
    
    lbank_ok = test_dns_and_connection()
    bitunix_ok = test_bitunix_simple()
    
    print("\n" + "=" * 35)
    print("📊 Test Results:")
    print(f"LBank: {'✅ Working' if lbank_ok else '❌ Failed'}")
    print(f"Bitunix: {'✅ Working' if bitunix_ok else '❌ Failed'}")
    
    if not lbank_ok and not bitunix_ok:
        print("\n🔍 Diagnosis: Network/DNS blocking")
        print("💡 Solution: Check VPN/Proxy settings")
    elif lbank_ok and not bitunix_ok:
        print("\n🔍 Diagnosis: Bitunix specific blocking")
    elif not lbank_ok and bitunix_ok:
        print("\n🔍 Diagnosis: LBank specific blocking")
    else:
        print("\n🎉 Both APIs are accessible!")

if __name__ == "__main__":
    main()
    input("\nPress Enter to exit...")
