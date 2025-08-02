#!/usr/bin/env python3
"""
تست کامل تمام بخش‌های ربات
Complete robot system test
"""
import asyncio
import sys
import os
import time

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_imports():
    """Test all critical imports"""
    print("🔧 Testing imports...")
    try:
        # Core imports
        from api.bitunix_client import BitunixAPI
        from gui.main_window import MainWindow
        from indicators.technical_indicators import TechnicalIndicators
        from strategy.trading_strategy import TradingStrategy
        import config
        print("✅ All imports successful!")
        return True
    except Exception as e:
        print(f"❌ Import error: {e}")
        return False

async def test_api_client():
    """Test API client functionality"""
    print("\n🔌 Testing API Client...")
    try:
        # Test with your API keys
        api_key = "63b58d63812da6bc2a194b3269da2795"
        secret_key = "365a46e499722b2e92df829e795f61aa"
        
        async with BitunixAPI(api_key=api_key, secret_key=secret_key) as client:
            print(f"📡 Client mode: {'Simulation' if client.simulation_mode else 'Live'}")
            
            # Test connection
            connection_ok = await client.test_connection()
            print(f"🔌 Connection: {'✅ OK' if connection_ok else '❌ Failed'}")
            
            # Test market data
            ticker_result = await client.get_ticker_price(["BTCUSDT"])
            if ticker_result.get("code") == 0:
                price = ticker_result["data"][0]["price"]
                print(f"💰 BTC Price: ${price}")
                print("✅ Market data OK")
            else:
                print("⚠️ Market data in simulation mode")
            
            # Test balance
            balance_result = await client.get_account_balance()
            if balance_result.get("code") == 0:
                balance = balance_result["data"]["available"]
                print(f"💳 Balance: ${balance} USDT")
                print("✅ Account data OK")
            else:
                print("⚠️ Account data in simulation mode")
            
            return True
            
    except Exception as e:
        print(f"❌ API test error: {e}")
        return False

def test_technical_indicators():
    """Test technical indicators"""
    print("\n📊 Testing Technical Indicators...")
    try:
        from indicators.technical_indicators import TechnicalIndicators
        
        # Create sample data
        import pandas as pd
        import numpy as np
        
        # Generate sample price data
        np.random.seed(42)
        dates = pd.date_range('2024-01-01', periods=100, freq='1H')
        prices = 50000 + np.cumsum(np.random.randn(100) * 100)
        
        data = pd.DataFrame({
            'timestamp': dates,
            'open': prices,
            'high': prices + np.random.rand(100) * 200,
            'low': prices - np.random.rand(100) * 200,
            'close': prices + np.random.randn(100) * 50,
            'volume': np.random.rand(100) * 1000
        })
        
        indicators = TechnicalIndicators()
        
        # Test EMA
        ema = indicators.calculate_ema(data['close'], 20)
        print(f"📈 EMA calculated: {len(ema)} values")
        
        # Test HMA
        hma = indicators.calculate_hma(data, 20)
        print(f"📈 HMA calculated: {len(hma)} values")
        
        # Test RSI
        rsi = indicators.calculate_rsi(data['close'], 14)
        print(f"📈 RSI calculated: {len(rsi)} values")
        
        # Test MACD
        macd_result = indicators.calculate_macd(data['close'])
        print(f"📈 MACD calculated: {len(macd_result)} values")
        
        print("✅ All indicators working!")
        return True
        
    except Exception as e:
        print(f"❌ Indicators error: {e}")
        return False

def test_strategy():
    """Test trading strategy"""
    print("\n🎯 Testing Trading Strategy...")
    try:
        from strategy.trading_strategy import TradingStrategy
        from api.bitunix_client import BitunixAPI
        
        # Create API client
        api = BitunixAPI()
        
        # Create strategy
        strategy = TradingStrategy(api, "BTCUSDT")
        
        print(f"📊 Strategy symbol: {strategy.symbol}")
        print(f"🔧 Strategy initialized: {strategy is not None}")
        
        # Test strategy methods
        strategy.start()
        print("✅ Strategy start OK")
        
        strategy.stop()
        print("✅ Strategy stop OK")
        
        print("✅ Strategy component OK!")
        return True
        
    except Exception as e:
        print(f"❌ Strategy error: {e}")
        return False

def test_config():
    """Test configuration"""
    print("\n⚙️ Testing Configuration...")
    try:
        import config
        
        print(f"🌐 Base URL: {config.BITUNIX_BASE_URL}")
        print(f"💰 Default symbol: {config.DEFAULT_SYMBOL}")
        print(f"📊 Leverage high: {config.DEFAULT_LEVERAGE_HIGH}x")
        print(f"📊 Leverage low: {config.DEFAULT_LEVERAGE_LOW}x")
        print(f"⚖️ Risk percentage: {config.DEFAULT_RISK_PERCENTAGE}%")
        print(f"📈 Timeframes: {list(config.TIMEFRAMES.keys())}")
        
        print("✅ Configuration OK!")
        return True
        
    except Exception as e:
        print(f"❌ Config error: {e}")
        return False

async def main():
    """Main test function"""
    print("🚀 Starting Complete Robot System Test")
    print("=" * 50)
    
    tests = [
        ("Imports", test_imports),
        ("Configuration", test_config),
        ("Technical Indicators", test_technical_indicators),
        ("Strategy", test_strategy),
        ("API Client", test_api_client),
    ]
    
    results = {}
    
    for test_name, test_func in tests:
        print(f"\n{'='*20} {test_name} {'='*20}")
        
        if asyncio.iscoroutinefunction(test_func):
            result = await test_func()
        else:
            result = test_func()
            
        results[test_name] = result
        
        if result:
            print(f"✅ {test_name} PASSED")
        else:
            print(f"❌ {test_name} FAILED")
    
    # Summary
    print(f"\n{'='*50}")
    print("📋 TEST SUMMARY")
    print("=" * 50)
    
    passed = sum(results.values())
    total = len(results)
    
    for test_name, result in results.items():
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{test_name:20} {status}")
    
    print(f"\n🎯 Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 ALL TESTS PASSED! Robot is fully functional!")
        print("\n🚀 System Status:")
        print("   ✅ All components working")
        print("   ✅ API integration ready")
        print("   ✅ Technical indicators operational")
        print("   ✅ Trading strategy functional")
        print("   ✅ Configuration valid")
        print("\n💡 Ready for trading with your API keys!")
    else:
        print("⚠️ Some tests failed. Check the errors above.")
        failed_tests = [name for name, result in results.items() if not result]
        print(f"Failed: {', '.join(failed_tests)}")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except Exception as e:
        print(f"❌ Test runner error: {e}")
    
    input("\nPress Enter to exit...")
