#!/usr/bin/env python3
"""
تست خیلی ساده Google + Bitunix
Very simple Google + Bitunix test
"""
import requests

def test_google():
    """Test Google connection"""
    print("🌐 Testing Google...")
    try:
        response = requests.get("https://www.google.com", timeout=2)
        if response.status_code == 200:
            print("✅ Google: Working")
            return True
        else:
            print(f"❌ Google: {response.status_code}")
    except Exception as e:
        print(f"❌ Google: {e}")
    return False

def test_bitunix():
    """Test Bitunix connection"""
    print("📡 Testing Bitunix...")
    try:
        response = requests.get("https://fapi.bitunix.com", timeout=5)
        print(f"📊 Bitunix Status: {response.status_code}")
        if response.status_code in [200, 404, 403]:  # Any response is good
            print("✅ Bitunix: Reachable")
            return True
        else:
            print(f"❌ Bitunix: {response.status_code}")
    except requests.exceptions.Timeout:
        print("⏰ Bitunix: Timeout")
    except Exception as e:
        print(f"❌ Bitunix: {e}")
    return False

def main():
    print("🔧 Simple Network Test")
    print("=" * 30)
    
    google_ok = test_google()
    bitunix_ok = test_bitunix()
    
    print("\n📋 Results:")
    print(f"Google: {'✅' if google_ok else '❌'}")
    print(f"Bitunix: {'✅' if bitunix_ok else '❌'}")
    
    if google_ok and bitunix_ok:
        print("\n🎉 VPN is working!")
        print("✅ Both connections successful")
    elif google_ok and not bitunix_ok:
        print("\n⚠️ Internet OK, Bitunix blocked")
        print("💡 Try different VPN server")
    elif not google_ok:
        print("\n❌ No internet connection")
        print("💡 Check your connection")

if __name__ == "__main__":
    main()
    input("\nPress Enter to exit...")
