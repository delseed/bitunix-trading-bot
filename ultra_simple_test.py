import requests

print("🚀 Bitunix Quick Test")
print("=" * 25)

try:
    print("📡 Connecting to Bitunix...")
    response = requests.get("https://fapi.bitunix.com/api/v1/futures/market/tickers?symbols=BTCUSDT", timeout=10)
    
    print(f"Status: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        print(f"Response code: {data.get('code')}")
        
        if data.get("code") == 0:
            print("✅ SUCCESS! You can connect to Bitunix!")
            price = data["data"][0]["price"]
            print(f"💰 BTC Price: ${price}")
            print("\n🎉 Your connection is working!")
        else:
            print(f"❌ API Error: {data.get('msg')}")
    else:
        print(f"❌ HTTP Error: {response.status_code}")
        
except Exception as e:
    print(f"❌ Connection failed: {e}")
    print("🔧 Check your VPN!")

input("\nPress Enter to exit...")
