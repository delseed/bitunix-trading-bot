#!/usr/bin/env python3
"""
تست کامل سیستم برای شناسایی مشکلات
Complete system test to identify issues
"""
import asyncio
import sys
import os
import traceback
import logging
import time
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.api.bitunix_client import BitunixAPI

# Setup detailed logging
logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')

async def detailed_system_test():
    """Complete system diagnostic test"""
    print("=" * 60)
    print("🔧 COMPLETE SYSTEM DIAGNOSTIC TEST")
    print("=" * 60)
    
    # Live trading credentials
    api_key = "a605af7d5b14a55eaccb6f0327874409" 
    secret_key = "540c7b8f0d58d7aa506a28d6ff91131b"
    
    print(f"🔑 API Key: {api_key[:8]}...{api_key[-8:]}")
    print(f"🔐 Secret Key: {secret_key[:8]}...{secret_key[-8:]}")
    
    try:
        # Test 1: API Client Creation
        print("\n" + "="*50)
        print("🧪 TEST 1: API Client Creation")
        print("="*50)
        
        async with BitunixAPI(api_key=api_key, secret_key=secret_key) as api:
            print(f"✅ API Client Created Successfully")
            print(f"📍 Base URL: {api.base_url}")
            print(f"🔄 Simulation Mode: {api.simulation_mode}")
            
            # Test 2: Basic Connection
            print("\n" + "="*50)
            print("🧪 TEST 2: Basic Connection Test")
            print("="*50)
            
            # Test public endpoint first (no auth needed)
            print("📡 Testing public endpoint...")
            ticker_result = await api.get_ticker_price(["BTCUSDT"])
            
            print(f"📊 Ticker Result Code: {ticker_result.get('code')}")
            print(f"📊 Ticker Result Message: {ticker_result.get('msg')}")
            
            if ticker_result.get("code") == 0:
                print("✅ Public API working correctly")
                data = ticker_result.get("data", [])
                if data:
                    btc_price = data[0].get("price", "Unknown")
                    print(f"💰 BTC Price: ${btc_price}")
            else:
                print("❌ Public API failed")
                return False
            
            # Test 3: Authentication Test
            print("\n" + "="*50)
            print("🧪 TEST 3: Authentication Test")
            print("="*50)
            
            print("🔐 Testing private endpoint (account balance)...")
            balance_result = await api.get_account_balance()
            
            print(f"💰 Balance Result Code: {balance_result.get('code')}")
            print(f"💰 Balance Result Message: {balance_result.get('msg')}")
            
            if balance_result.get("code") == 0:
                print("✅ Authentication working correctly")
                data = balance_result.get("data", [])
                
                if isinstance(data, list) and len(data) > 0:
                    account_data = data[0]
                    available = account_data.get("available", "0")
                    margin_coin = account_data.get("marginCoin", "USDT")
                    print(f"💰 Available Balance: ${available} {margin_coin}")
                elif isinstance(data, dict):
                    available = data.get("available", "0")
                    margin_coin = data.get("marginCoin", "USDT")
                    print(f"💰 Available Balance: ${available} {margin_coin}")
                else:
                    print("⚠️  No balance data (account might be empty)")
                    
            else:
                print("❌ Authentication failed")
                print(f"❌ Error Details: {balance_result}")
                
                # Let's check what's wrong with signature
                print("\n🔍 DEBUGGING SIGNATURE...")
                
                # Manual signature test
                import random
                import string
                import hashlib
                
                timestamp = str(int(time.time() * 1000))
                nonce = ''.join(random.choices(string.ascii_letters + string.digits, k=32))
                query_params = "marginCoin=USDT"
                
                print(f"🕐 Timestamp: {timestamp}")
                print(f"🎲 Nonce: {nonce}")
                print(f"🔗 Query Params: {query_params}")
                
                # Step 1: digest
                digest_input = nonce + timestamp + api_key + query_params + ""
                print(f"📝 Digest Input: {digest_input}")
                
                digest = hashlib.sha256(digest_input.encode('utf-8')).hexdigest()
                print(f"🔢 Digest: {digest}")
                
                # Step 2: signature
                sign_input = digest + secret_key
                signature = hashlib.sha256(sign_input.encode('utf-8')).hexdigest()
                print(f"✍️  Final Signature: {signature}")
                
                return False
            
            # Test 4: Multiple Symbol Test
            print("\n" + "="*50)
            print("🧪 TEST 4: Multiple Symbol Test")
            print("="*50)
            
            symbols = ["BTCUSDT", "ETHUSDT", "BNBUSDT"]
            multi_ticker = await api.get_ticker_price(symbols)
            
            if multi_ticker.get("code") == 0:
                print("✅ Multiple symbol fetch working")
                tickers = multi_ticker.get("data", [])
                for ticker in tickers:
                    symbol = ticker.get("symbol", "N/A")
                    price = ticker.get("price", "0")
                    print(f"📊 {symbol}: ${price}")
            else:
                print("❌ Multiple symbol fetch failed")
            
            # Test 5: Network Latency Test
            print("\n" + "="*50)
            print("🧪 TEST 5: Network Latency Test")
            print("="*50)
            
            start_time = time.time()
            latency_test = await api.get_ticker_price(["BTCUSDT"])
            end_time = time.time()
            
            latency = (end_time - start_time) * 1000  # Convert to ms
            print(f"⏱️  API Latency: {latency:.2f}ms")
            
            if latency < 1000:
                print("✅ Good latency")
            elif latency < 3000:
                print("⚠️  Moderate latency")
            else:
                print("❌ High latency - might cause issues")
            
            print("\n" + "="*60)
            print("🎯 FINAL SYSTEM STATUS")
            print("="*60)
            
            if ticker_result.get("code") == 0 and balance_result.get("code") == 0:
                print("🎉 ✅ ALL TESTS PASSED - SYSTEM WORKING PERFECTLY!")
                print("🚀 Your trading bot is ready for live trading!")
                return True
            elif ticker_result.get("code") == 0:
                print("🔶 ⚠️  PUBLIC API WORKING, AUTHENTICATION ISSUES")
                print("🔧 Need to fix authentication/signature")
                return False
            else:
                print("🔴 ❌ SYSTEM NOT WORKING - MULTIPLE ISSUES")
                print("🔧 Need to investigate network/API issues")
                return False
                
    except Exception as e:
        print(f"\n❌ CRITICAL ERROR: {e}")
        print("🐛 Full traceback:")
        traceback.print_exc()
        return False

def main():
    """Run the complete system test"""
    print("🚀 Starting Complete System Test...")
    
    try:
        success = asyncio.run(detailed_system_test())
        
        if success:
            print("\n🎉 SUCCESS: System is working correctly!")
        else:
            print("\n❌ FAILURE: System needs fixes!")
            
    except Exception as e:
        print(f"❌ Critical error in main: {e}")
        traceback.print_exc()
    
    print("\n=== Test Complete ===")

if __name__ == "__main__":
    main()
    input("\nPress Enter to exit...")
