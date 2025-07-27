import asyncio
import json
import logging
import time
import hashlib
import hmac
import os
from typing import Dict, Any, Optional, List, Union
import aiohttp
from urllib.parse import urlencode

logger = logging.getLogger(__name__)

class BitunixAPI:
    def __init__(self, api_key: Optional[str] = None, secret_key: Optional[str] = None, testnet: bool = False):
        # Try to get API keys from environment variables if not provided
        self.api_key = api_key or os.getenv('BITUNIX_API_KEY')
        self.secret_key = secret_key or os.getenv('BITUNIX_SECRET_KEY')
        self.testnet = testnet
        
        # Real API mode - set to False for live trading
        self.simulation_mode = not (self.api_key and self.secret_key)
        
        if testnet:
            self.base_url = "https://api-testnet.bitunix.com"  # Testnet URL (if available)
        else:
            self.base_url = "https://fapi.bitunix.com"  # Mainnet URL
            
        self.session: Optional[aiohttp.ClientSession] = None
        
        # Simulation data (fallback when no API keys)
        self.simulation_balance = 1000.0  # Start with $1000 USDT
        self.simulation_positions: List[Dict[str, Any]] = []
        
        # Setup logging
        self.logger = logging.getLogger(__name__)
        if not self.logger.handlers:
            handler = logging.StreamHandler()
            formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
            handler.setFormatter(formatter)
            self.logger.addHandler(handler)
            self.logger.setLevel(logging.INFO)
        
        if self.simulation_mode:
            self.logger.warning("⚠️  Running in SIMULATION mode - no API keys provided")
        else:
            self.logger.info(f"✅ Connected to Bitunix {'Testnet' if testnet else 'Mainnet'}")
    
    async def __aenter__(self):
        self.session = aiohttp.ClientSession()
        return self
        
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.session:
            await self.session.close()
    
    def update_credentials(self, api_key: str, secret_key: str):
        """Update API credentials"""
        self.api_key = api_key
        self.secret_key = secret_key
        self.simulation_mode = not (api_key and secret_key)
        
        if not self.simulation_mode:
            self.logger.info("API credentials updated - Real trading mode enabled")
        else:
            self.logger.info("No credentials provided - Simulation mode enabled")
    
    def _generate_signature(self, nonce: str, timestamp: str, query_params: str = "", body: str = "") -> str:
        """Generate signature for API requests using Bitunix's official format"""
        if not self.secret_key or not self.api_key:
            return ""
            
        try:
            # Bitunix official signature format (from documentation):
            # Step 1: digest = SHA256(nonce + timestamp + api-key + queryParams + body)
            digest_input = nonce + timestamp + self.api_key + query_params + body
            self.logger.debug(f"Digest input: {digest_input}")
            
            digest = hashlib.sha256(digest_input.encode('utf-8')).hexdigest()
            self.logger.debug(f"Digest: {digest}")
            
            # Step 2: sign = SHA256(digest + secretKey)
            sign_input = digest + self.secret_key
            signature = hashlib.sha256(sign_input.encode('utf-8')).hexdigest()
            
            self.logger.debug(f"Final signature: {signature}")
            return signature
            
        except Exception as e:
            self.logger.error(f"Signature generation failed: {e}")
            return ""
    
    def _get_headers(self, query_params: str = "", body: str = "") -> Dict[str, str]:
        """Generate headers for API requests"""
        if not self.api_key or self.simulation_mode:
            return {
                'Content-Type': 'application/json',
                'User-Agent': 'CryptoScalper-AI/1.0'
            }
        
        # Generate timestamp in milliseconds
        timestamp = str(int(time.time() * 1000))
        
        # Generate nonce (32-character random string as per Bitunix docs)
        import random
        import string
        nonce = ''.join(random.choices(string.ascii_letters + string.digits, k=32))
        
        signature = self._generate_signature(nonce, timestamp, query_params, body)
        
        headers = {
            'api-key': self.api_key,
            'nonce': nonce,
            'timestamp': timestamp,
            'sign': signature,
            'Content-Type': 'application/json',
            'User-Agent': 'CryptoScalper-AI/1.0'
        }
        
        self.logger.debug(f"Request headers: nonce={nonce}, timestamp={timestamp}, signature={signature[:16]}...")
        return headers
    
    async def _make_request(self, method: str, endpoint: str, params: Optional[Dict[str, Any]] = None, data: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Make HTTP request to Bitunix API"""
        if not self.session:
            self.session = aiohttp.ClientSession()
        
        url = f"{self.base_url}{endpoint}"
        
        # Prepare query parameters
        query_params = ""
        if params:
            # Sort parameters by key for signature (ASCII order)
            sorted_params = sorted(params.items())
            # Create query string in Bitunix format: key=value&key=value
            query_parts = []
            for key, value in sorted_params:
                query_parts.append(f"{key}={value}")
            query_params = "&".join(query_parts)
            
        # Prepare body
        body = ""
        if data:
            body = json.dumps(data, separators=(',', ':'))  # Remove spaces
        
        headers = self._get_headers(query_params, body)
        
        try:
            self.logger.info(f"🌐 {method} {url} - Params: {params}")
            
            timeout = aiohttp.ClientTimeout(total=10)
            
            if method.upper() == 'GET':
                async with self.session.get(url, params=params, headers=headers, timeout=timeout) as response:
                    response_text = await response.text()
                    self.logger.debug(f"Raw response: {response_text}")
                    
                    if response.status == 200:
                        result = json.loads(response_text)
                    else:
                        result = {"code": response.status, "msg": f"HTTP {response.status}", "data": None}
                        
            elif method.upper() == 'POST':
                async with self.session.post(url, params=params, data=body, headers=headers, timeout=timeout) as response:
                    response_text = await response.text()
                    self.logger.debug(f"Raw response: {response_text}")
                    
                    if response.status == 200:
                        result = json.loads(response_text)
                    else:
                        result = {"code": response.status, "msg": f"HTTP {response.status}", "data": None}
            else:
                raise ValueError(f"Unsupported HTTP method: {method}")
            
            self.logger.info(f"📊 API Response: Code={result.get('code')}, Msg={result.get('msg')}")
            return result
            
        except asyncio.TimeoutError:
            self.logger.error("⏰ API request timeout")
            return {"code": -1, "msg": "Request timeout", "data": None}
        except Exception as e:
            self.logger.error(f"❌ API request failed: {e}")
            return {"code": -1, "msg": f"Request failed: {str(e)}", "data": None}
    
    async def get_account_balance(self, margin_coin: str = "USDT") -> Dict[str, Any]:
        """Get account balance"""
        if self.simulation_mode:
            # Simulation response
            self.logger.info(f"💰 Simulation Balance: ${self.simulation_balance:.2f} {margin_coin}")
            return {
                "code": 0,
                "msg": "Success",
                "data": {
                    "available": str(self.simulation_balance),
                    "frozen": "0.0",
                    "margin": "0.0",
                    "marginCoin": margin_coin
                }
            }
        
        endpoint = "/api/v1/futures/account"
        params = {"marginCoin": margin_coin}
        
        result = await self._make_request("GET", endpoint, params=params)
        
        if result.get("code") == 0:
            # According to Bitunix docs, data is an array, not object
            balance_data_array = result.get("data", [])
            if balance_data_array and len(balance_data_array) > 0:
                balance_data = balance_data_array[0]  # Get first item from array
                available = balance_data.get("available", "0")
                self.logger.info(f"💰 Real Balance: ${available} {margin_coin}")
        
        return result
    
    async def get_ticker_price(self, symbols: Optional[List[str]] = None) -> Dict[str, Any]:
        """Get ticker prices"""
        if self.simulation_mode:
            # Simulation response with realistic crypto prices
            default_symbols = ["BTCUSDT", "ETHUSDT", "BNBUSDT", "ADAUSDT", "XRPUSDT"]
            symbols = symbols or default_symbols
            
            # Add some random price variation for realism
            import random
            base_prices = {
                "BTCUSDT": 43250.5,
                "ETHUSDT": 2580.3,
                "BNBUSDT": 315.8,
                "ADAUSDT": 0.485,
                "XRPUSDT": 0.618
            }
            
            tickers = []
            for symbol in symbols:
                if symbol in base_prices:
                    # Add small random variation
                    variation = random.uniform(-0.02, 0.02)  # ±2%
                    current_price = base_prices[symbol] * (1 + variation)
                    
                    price_str = f"{current_price:.4f}" if current_price < 1 else f"{current_price:.2f}"
                    
                    tickers.append({
                        "symbol": symbol,
                        "price": price_str,  # This is what quick_price_test.py expects
                        "lastPrice": price_str,
                        "markPrice": price_str,
                        "open": f"{current_price * 0.98:.4f}",
                        "high": f"{current_price * 1.02:.4f}",
                        "low": f"{current_price * 0.97:.4f}",
                        "last": price_str,
                        "priceChangePercent": f"{random.uniform(-5, 5):.2f}",  # Random daily change
                        "volume": str(random.randint(1000000, 5000000)),
                        "quoteVol": str(random.randint(1000000, 5000000)),
                        "baseVol": f"{random.uniform(20, 100):.2f}"
                    })
            
            self.logger.info(f"📈 Simulation Prices: {len(tickers)} symbols updated")
            return {
                "code": 0,
                "msg": "Success",
                "data": tickers
            }
        
        endpoint = "/api/v1/futures/market/tickers"
        params: Dict[str, Any] = {}
        if symbols:
            params["symbols"] = ",".join(symbols)
        
        result = await self._make_request("GET", endpoint, params=params)
        
        if result.get("code") == 0:
            tickers = result.get("data", [])
            self.logger.info(f"📈 Real Prices: {len(tickers)} symbols fetched")
        
        return result
    
    async def place_order(self, symbol: str, side: str, quantity: float, 
                         price: Optional[float] = None, order_type: str = "MARKET",
                         trade_side: str = "OPEN", leverage: int = 10) -> Dict[str, Any]:
        """Place a futures order"""
        if self.simulation_mode:
            # Simulation response
            order_id = f"SIM_{int(time.time() * 1000)}"
            self.logger.info(f"📋 Simulation Order: {side} {quantity} {symbol} at {order_type}")
            return {
                "code": 0,
                "msg": "Success",
                "data": {
                    "orderId": order_id,
                    "clientId": f"client_{order_id}"
                }
            }
        
        endpoint = "/api/v1/futures/trade/place_order"
        
        order_data = {
            "symbol": symbol,
            "side": side.upper(),
            "qty": str(quantity),
            "tradeSide": trade_side.upper(),
            "orderType": order_type.upper()
        }
        
        if order_type.upper() == "LIMIT" and price is not None:
            order_data["price"] = str(price)
        
        self.logger.info(f"📋 Real Order: {side} {quantity} {symbol} at {order_type}")
        return await self._make_request("POST", endpoint, data=order_data)
    
    async def get_positions(self) -> Dict[str, Any]:
        """Get current positions"""
        if self.simulation_mode:
            self.logger.info(f"📊 Simulation Positions: {len(self.simulation_positions)}")
            return {
                "code": 0,
                "msg": "Success", 
                "data": self.simulation_positions
            }
        
        endpoint = "/api/v1/futures/position/get_pending_positions"
        result = await self._make_request("GET", endpoint)
        
        if result.get("code") == 0:
            positions = result.get("data", [])
            self.logger.info(f"📊 Real Positions: {len(positions)}")
        
        return result
    
    async def close_all_positions(self) -> Dict[str, Any]:
        """Close all open positions"""
        if self.simulation_mode:
            closed_count = len(self.simulation_positions)
            self.simulation_positions = []
            self.logger.info(f"❌ Simulation: Closed {closed_count} positions")
            return {
                "code": 0,
                "msg": "Success",
                "data": {"closed_positions": closed_count}
            }
        
        endpoint = "/api/v1/futures/trade/close_all_position"
        result = await self._make_request("POST", endpoint)
        
        if result.get("code") == 0:
            self.logger.info("❌ Real: All positions closed")
        
        return result
    
    def set_simulation_mode(self, enabled: bool):
        """Enable or disable simulation mode"""
        if enabled or not (self.api_key and self.secret_key):
            self.simulation_mode = True
            self.logger.warning("⚠️  Simulation mode enabled")
        else:
            self.simulation_mode = False
            self.logger.info("✅ Live trading mode enabled")
    
    def update_simulation_balance(self, new_balance: float):
        """Update simulation balance"""
        self.simulation_balance = new_balance
        self.logger.info(f"💰 Simulation balance updated: ${new_balance:.2f}")
    
    async def test_connection(self) -> bool:
        """Test API connection"""
        try:
            self.logger.info("🔌 Testing connection...")
            result = await self.get_ticker_price(["BTCUSDT"])
            success = result.get("code") == 0
            
            if success:
                if self.simulation_mode:
                    self.logger.info("✅ Simulation mode connection OK")
                else:
                    self.logger.info("✅ Real API connection OK")
            else:
                self.logger.error(f"❌ Connection test failed: {result.get('msg')}")
                
            return success
        except Exception as e:
            self.logger.error(f"❌ Connection test error: {e}")
            return False

    # Synchronous wrapper methods for GUI usage
    def sync_test_connection(self) -> bool:
        """Synchronous wrapper for test_connection"""
        try:
            return asyncio.run(self._run_async_method(self.test_connection))
        except Exception as e:
            self.logger.error(f"❌ Sync test connection error: {e}")
            return False
    
    def sync_get_balance(self, margin_coin: str = "USDT") -> Dict[str, Any]:
        """Synchronous wrapper for get_account_balance"""
        try:
            return asyncio.run(self._run_async_method(self.get_account_balance, margin_coin))
        except Exception as e:
            self.logger.error(f"❌ Sync get balance error: {e}")
            return {"code": -1, "msg": f"Error: {e}", "data": None}
    
    def sync_get_ticker_price(self, symbols: Optional[List[str]] = None) -> Dict[str, Any]:
        """Synchronous wrapper for get_ticker_price"""
        try:
            return asyncio.run(self._run_async_method(self.get_ticker_price, symbols))
        except Exception as e:
            self.logger.error(f"❌ Sync get ticker price error: {e}")
            return {"code": -1, "msg": f"Error: {e}", "data": None}
    
    async def _run_async_method(self, method, *args, **kwargs):
        """Helper method to run async methods with proper session management"""
        if not self.session:
            self.session = aiohttp.ClientSession()
            should_close = True
        else:
            should_close = False
            
        try:
            result = await method(*args, **kwargs)
            return result
        finally:
            if should_close and self.session:
                await self.session.close()
                self.session = None
