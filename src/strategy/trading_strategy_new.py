import asyncio
import threading
import time
from typing import Optional, Callable, Dict, Any
from ..api.bitunix_client import BitunixAPI

class TradingStrategy:
    def __init__(self, api: BitunixAPI, symbol: str = "BTCUSDT"):
        self.api = api
        self.symbol = symbol
        self.running = False
        self.auto_trading_enabled = False
        self.gui_callback: Optional[Callable] = None
        
        print(f"TradingStrategy initialized for {symbol}")

    def set_auto_trading(self, enabled: bool):
        """Enable/disable automatic trading"""
        self.auto_trading_enabled = enabled
        print(f"Auto trading {'enabled' if enabled else 'disabled'}")

    def start_real_time_monitoring(self):
        """Start real-time price monitoring with polling"""
        def price_polling():
            while self.running:
                try:
                    # Use async wrapper for price fetching
                    loop = asyncio.new_event_loop()
                    asyncio.set_event_loop(loop)
                    
                    result = loop.run_until_complete(self.api.get_ticker_price([self.symbol]))
                    
                    if result.get("code") == 0:
                        tickers = result.get("data", [])
                        if tickers:
                            price = float(tickers[0]["lastPrice"])
                            if hasattr(self, 'gui_callback') and self.gui_callback:
                                self.gui_callback('price_update', {'price': price})
                    
                    loop.close()
                    time.sleep(5)  # Poll every 5 seconds
                except Exception as e:
                    print(f"Price polling error: {e}")
                    time.sleep(10)
        
        polling_thread = threading.Thread(target=price_polling, daemon=True)
        polling_thread.start()
        print(f"Started price monitoring for {self.symbol}")

    def set_gui_callback(self, callback):
        """Set GUI callback for updates"""
        self.gui_callback = callback

    def stop(self):
        """Stop the trading strategy"""
        self.running = False
        self.auto_trading_enabled = False
        print(f"Strategy stopped for {self.symbol}")

    def get_current_price(self):
        """Get current price synchronously"""
        try:
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
            
            result = loop.run_until_complete(self.api.get_ticker_price([self.symbol]))
            
            if result.get("code") == 0:
                tickers = result.get("data", [])
                if tickers:
                    price = float(tickers[0]["lastPrice"])
                    loop.close()
                    return price
            
            loop.close()
            return None
        except Exception as e:
            print(f"Get current price error: {e}")
            return None

    def get_balance(self):
        """Get account balance synchronously"""
        try:
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
            
            result = loop.run_until_complete(self.api.get_account_balance())
            
            if result.get("code") == 0:
                balance_data = result.get("data", {})
                available = float(balance_data.get("available", "0"))
                loop.close()
                return available
            
            loop.close()
            return 0.0
        except Exception as e:
            print(f"Get balance error: {e}")
            return 0.0

    def close_all_positions(self):
        """Close all positions synchronously"""
        try:
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
            
            result = loop.run_until_complete(self.api.close_all_positions())
            
            loop.close()
            return result.get("code") == 0
        except Exception as e:
            print(f"Close positions error: {e}")
            return False

    def async_start(self):
        """Start the strategy asynchronously"""
        self.running = True
        self.start_real_time_monitoring()
        print(f"Strategy started for {self.symbol}")

    def place_manual_trade(self, side: str, amount: float = 0.01):
        """Place a manual trade"""
        try:
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
            
            current_price = self.get_current_price()
            if not current_price:
                return {"success": False, "message": "Could not get current price"}
            
            # Adjust price slightly for market orders
            if side.upper() == "BUY":
                price = current_price * 1.001  # Buy slightly above market
            else:
                price = current_price * 0.999  # Sell slightly below market
            
            result = loop.run_until_complete(
                self.api.place_order(
                    symbol=self.symbol,
                    side=side.upper(),
                    order_type="LIMIT",
                    quantity=amount,
                    price=price
                )
            )
            
            loop.close()
            
            if result.get("code") == 0:
                return {"success": True, "message": f"{side.upper()} order placed successfully"}
            else:
                return {"success": False, "message": f"Order failed: {result.get('msg', 'Unknown error')}"}
                
        except Exception as e:
            print(f"Manual trade error: {e}")
            return {"success": False, "message": f"Trade error: {str(e)}"}

    def test_api_connection(self):
        """Test API connection"""
        try:
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
            
            # Test ticker price
            result = loop.run_until_complete(self.api.get_ticker_price([self.symbol]))
            
            if result.get("code") == 0:
                tickers = result.get("data", [])
                if tickers:
                    price = float(tickers[0]["lastPrice"])
                    loop.close()
                    return {"success": True, "price": price, "message": "API connection successful"}
            
            loop.close()
            return {"success": False, "message": "Failed to get price data"}
            
        except Exception as e:
            print(f"API test error: {e}")
            return {"success": False, "message": f"Connection error: {str(e)}"}
