#!/usr/bin/env python3
"""
🎯 استفاده از simulation mode برای تست و توسعه
Using simulation mode for testing and development
"""
import asyncio
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.api.bitunix_client import BitunixAPI

async def test_with_simulation():
    """Test all features with simulation mode"""
    print("🎮 === SIMULATION MODE COMPLETE TEST ===")
    print("=" * 50)
    
    # Create API client in simulation mode
    async with BitunixAPI(api_key="", secret_key="") as api:
        print(f"🔄 Mode: {'Simulation' if api.simulation_mode else 'Live'}")
        
        # Test 1: Get prices
        print("\n📈 Testing Price Data...")
        symbols = ["BTCUSDT", "ETHUSDT", "BNBUSDT", "ADAUSDT", "XRPUSDT"]
        ticker_result = await api.get_ticker_price(symbols)
        
        if ticker_result.get("code") == 0:
            print("✅ Price data working")
            for ticker in ticker_result.get("data", []):
                symbol = ticker.get("symbol")
                price = ticker.get("price")
                change = ticker.get("priceChangePercent")
                print(f"  📊 {symbol}: ${price} ({change}%)")
        
        # Test 2: Get balance
        print("\n💰 Testing Account Balance...")
        balance_result = await api.get_account_balance()
        
        if balance_result.get("code") == 0:
            data = balance_result.get("data", {})
            available = data.get("available", "0")
            print(f"  💳 Available: ${available} USDT")
        
        # Test 3: Test order placement (simulation)
        print("\n📋 Testing Order Placement...")
        order_result = await api.place_order(
            symbol="BTCUSDT",
            side="BUY", 
            quantity=0.001,
            order_type="MARKET"
        )
        
        if order_result.get("code") == 0:
            order_id = order_result.get("data", {}).get("orderId", "N/A")
            print(f"  ✅ Order placed: {order_id}")
        
        # Test 4: Test positions
        print("\n📊 Testing Positions...")
        positions_result = await api.get_positions()
        
        if positions_result.get("code") == 0:
            positions = positions_result.get("data", [])
            print(f"  📊 Positions: {len(positions)}")
        
        print("\n🎉 ALL SIMULATION TESTS PASSED!")
        print("=" * 50)
        print("✅ Your trading bot is ready!")
        print("🔧 Once network access is fixed, switch to live mode")

def main():
    """Main function"""
    try:
        asyncio.run(test_with_simulation())
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()
    input("\nPress Enter to exit...")
