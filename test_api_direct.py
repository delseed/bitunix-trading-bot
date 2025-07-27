#!/usr/bin/env python3
"""Simple test script to check API connection"""

import os
import sys
import asyncio
from dotenv import load_dotenv

# Add project root to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.api.bitunix_client import BitunixAPI

load_dotenv()

async def test_api():
    """Test API connection directly"""
    try:
        # Initialize API
        api = BitunixAPI()
        
        # Get credentials from .env
        api_key = os.getenv('BITUNIX_API_KEY')
        secret_key = os.getenv('BITUNIX_SECRET_KEY')
        
        print(f"🔑 API Key: {api_key[:10]}..." if api_key else "❌ No API Key")
        print(f"🔐 Secret: {secret_key[:10]}..." if secret_key else "❌ No Secret")
        
        if api_key and secret_key:
            # Update credentials
            api.update_credentials(api_key, secret_key)
            print(f"✅ Credentials updated - Real mode: {not api.simulation_mode}")
            
            # Test ticker price
            print("🔍 Testing ticker price...")
            result = await api.get_ticker_price(["BTCUSDT"])
            print(f"📊 Ticker result: {result}")
            
            # Test account balance
            print("💰 Testing account balance...")
            balance_result = await api.get_account_balance()
            print(f"💵 Balance result: {balance_result}")
            
        else:
            print("⚠️ Running in simulation mode")
            result = await api.get_ticker_price(["BTCUSDT"])
            print(f"📊 Simulation ticker: {result}")
            
    except Exception as e:
        print(f"❌ Test failed: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test_api())
