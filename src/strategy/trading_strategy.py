import asyncio
import time
from typing import List
import threading
import json

import os
from src.api.bitunix_client import BitunixAPI
from src.indicators.technical_analysis import TechnicalIndicators
from config import (
    TIMEFRAMES, DEFAULT_LEVERAGE_HIGH, DEFAULT_LEVERAGE_LOW,
    DEFAULT_RISK_PERCENTAGE, EMA_PERIOD_H1, HMA_PERIOD_M15,
    HMA_PERIOD_M5, HMA_PERIOD_M3, RSI_PERIOD, MACD_FAST,
    MACD_SLOW, MACD_SIGNAL, ATR_PERIOD, DIVERGENCE_LOOKBACK,
    STOP_LOSS_ATR_MULTIPLIER, RISK_REWARD_RATIO,
    PARTIAL_PROFIT_1, PARTIAL_PROFIT_2, TRAILING_PROFIT,
    BUFFER_MAX_LEN
)

class TradingStrategy:
    """
    Core trading strategy implementing multi-timeframe filters
    and compound profit management.
    """
    def __init__(self, symbol: str):
        self.symbol = symbol
        # Initialize with new async API
        self.api = BitunixAPI()
        self.running = False
        self.auto_trading_enabled = False  # Add auto trading flag
        self.thread = None
        # store log messages for GUI display
        self.log_messages: List[str] = []
        # buffer for websocket kline data
        self.klines_buffer = {tf: [] for tf in TIMEFRAMES}
        
        print(f"✓ Strategy initialized for {symbol}")

    async def async_start(self):
        """Start the trading strategy asynchronously"""
        async with self.api:
            self.running = True
            await self._run_async_loop()

    def start(self):
        """Start the trading strategy in a separate thread"""
        if self.running:
            return
        self.running = True
        self.thread = threading.Thread(target=self._run_sync_wrapper, daemon=True)
        self.thread.start()

    def _run_sync_wrapper(self):
        """Wrapper to run async code in thread"""
        asyncio.run(self.async_start())

    async def _run_async_loop(self):
        """Main async trading loop"""
        while self.running:
            try:
                if self.auto_trading_enabled:
                    await self._analyze_and_trade()
                await asyncio.sleep(30)  # Check every 30 seconds
            except Exception as e:
                print(f"Trading loop error: {e}")
                await asyncio.sleep(60)  # Wait longer on error

    async def _analyze_and_trade(self):
        """Analyze market and execute trades if conditions are met"""
        try:
            # Get current market data
            ticker_result = await self.api.get_ticker_price([self.symbol])
            if ticker_result.get("code") != 0:
                return
            
            tickers = ticker_result.get("data", [])
            if not tickers:
                return
                
            current_price = float(tickers[0]["lastPrice"])
            
            # Basic signal generation (simplified for now)
            signal = self._generate_signal(current_price)
            
            if signal and signal != "HOLD":
                await self._execute_trade(signal, current_price)
                
        except Exception as e:
            print(f"Analysis error: {e}")

    def _generate_signal(self, price: float) -> str:
        """Generate trading signal based on price action"""
        # Simplified signal generation for testing
        # In real implementation, this would use technical indicators
        
        # For now, just return HOLD to prevent accidental trades
        return "HOLD"

    async def _execute_trade(self, signal: str, price: float):
        """Execute trade based on signal"""
        try:
            if not self.auto_trading_enabled:
                return
                
            # Calculate position size (1% risk)
            balance_result = await self.api.get_account_balance()
            if balance_result.get("code") != 0:
                return
                
            balance_data = balance_result.get("data", {})
            available = float(balance_data.get("available", "0"))
            
            risk_amount = available * 0.01  # 1% risk
            position_size = risk_amount / price  # Simple calculation
            
            # Minimum position size check
            if position_size < 0.001:
                position_size = 0.001
            
            # Place order
            side = "BUY" if signal == "LONG" else "SELL"
            result = await self.api.place_order(
                symbol=self.symbol,
                side=side,
                quantity=position_size,
                order_type="MARKET"
            )
            
            if result.get("code") == 0:
                print(f"Order executed: {side} {position_size} {self.symbol}")
            else:
                print(f"Order failed: {result.get('msg')}")
                
        except Exception as e:
            print(f"Trade execution error: {e}")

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
                    import asyncio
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

    def _process_new_kline(self, kline):
        """Process new completed kline for trading signals"""
        try:
            # Simple processing for now
            price = float(kline.get('c', 0))
            if price > 0:
                print(f"New kline processed: {self.symbol} @ ${price:.2f}")
        except Exception as e:
            print(f"Kline processing error: {e}")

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
            import asyncio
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
            import asyncio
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
            import asyncio
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
            
            result = loop.run_until_complete(self.api.close_all_positions())
            
            loop.close()
            return result.get("code") == 0
        except Exception as e:
            print(f"Close positions error: {e}")
            return False

    async def _process_kline_data(self, kline):
        """Process kline data and execute trading step"""
        try:
            # Create mock data structure that _execute_step expects
            data = {
                'symbol': self.symbol,
                'price': float(kline['c'])
            }
            
            signal = self._execute_step(data)
                
                if signal:
                    print(f"🎯 New trading signal detected")
                    
                    # Just notify GUI (auto trading is handled in _execute_step)
                    if hasattr(self, 'gui_callback') and self.gui_callback:
                        self.gui_callback('signal_generated', {'action': 'SIGNAL_DETECTED', 'price': data['price']})
                        
        except Exception as e:
            print(f"Process new kline error: {e}")

    def set_gui_callback(self, callback):
        """Set callback function for GUI updates"""
        self.gui_callback = callback

    def update_symbol(self, symbol: str):
        """Update trading symbol and restart monitoring"""
        old_symbol = self.symbol
        self.symbol = symbol
        print(f"Symbol updated from {old_symbol} to {symbol}")
        
        # Restart if running
        if self.running:
            self.stop()
            time.sleep(1)
            self.start()

    def stop(self):
        """Stop the trading strategy"""
        self.running = False
        
        # Stop WebSocket if available
        if hasattr(self.api, 'stop_websocket'):
            self.api.stop_websocket()
            
        if self.thread:
            self.thread.join(timeout=1)
        
        print("✓ Strategy stopped")

    def set_auto_trading(self, enabled: bool):
        """Enable or disable automatic trading"""
        self.auto_trading_enabled = enabled
        if enabled:
            print(f"🤖 Auto trading ENABLED for {self.symbol}")
        else:
            print(f"⏹️ Auto trading DISABLED for {self.symbol}")

    def _run_loop(self):
        """Main loop for fetching data and evaluating strategy"""
        while self.running:
            try:
                # 1. Fetch klines for all timeframes
                data = {tf: self.api.get_klines(self.symbol, interval) or []
                        for tf, interval in TIMEFRAMES.items()}
                # 2. Evaluate entry signal
                signal = self._evaluate_entry(data)
                if signal in ['BUY', 'SELL']:
                    # log detected signal
                    self.log_messages.append(f"Signal {signal} detected")
                    # 3. Determine stop loss and take profit via ATR
                    # Parse M3 data for ATR calculation
                    m3 = data.get('M3', [])
                    ts, opens, highs, lows, closes = self._parse_klines(m3)
                    atr_vals = TechnicalIndicators.atr(highs, lows, closes, ATR_PERIOD)
                    if not atr_vals:
                        continue
                    atr = atr_vals[-1]
                    # Entry price from last close of M5
                    m5 = data.get('M5', [])
                    _, _, _, _, closes5 = self._parse_klines(m5)
                    entry_price = closes5[-1] if closes5 else 0.0
                    # Stop loss price
                    sl_dist = atr * STOP_LOSS_ATR_MULTIPLIER
                    if signal == 'BUY':
                        stop_loss = entry_price - sl_dist
                        take_profit = entry_price + sl_dist * RISK_REWARD_RATIO
                    else:
                        stop_loss = entry_price + sl_dist
                        take_profit = entry_price - sl_dist * RISK_REWARD_RATIO
                    # 4. Calculate position size and leverage
                    qty, lev = self._calculate_position_size(stop_loss, signal)
                    # log position sizing
                    self.log_messages.append(
                        f"Sizing -> qty={qty:.4f}, lev={lev}, SL={stop_loss:.4f}, TP={take_profit:.4f}"
                    )
                    # 5. Place trade with partial profit and trailing stop
                    self._place_trade(signal, qty, lev, entry_price, sl_dist)
                # 6. Sleep until next cycle
                time.sleep(60)
            except Exception as e:
                self.log_messages.append(f"Strategy loop error: {e}")
                time.sleep(5)

    def _start_ws(self):
        """Initialize WebSocket connection for real-time klines"""
        # intervals are values like '1h','15m','5m','3m'
        # Keep reconnecting while running
        while self.running:
            try:
                self.loop.run_until_complete(
                    self.api.connect_websocket(self.symbol, list(TIMEFRAMES.values()), self._on_ws_message)
                )
            except Exception as e:
                # log and retry after delay
                self.log_messages.append(f"WebSocket error: {e}, reconnecting in 5s")
                time.sleep(5)

    async def _on_ws_message(self, msg):
        """Handle incoming WebSocket kline message"""
        data = json.loads(msg)
        k = data.get('k', {})  # kline data
        if k.get('x'):  # ensure the candle is closed
            interval = k.get('i')  # interval label
            # update buffer with cleanup
            buf = self.klines_buffer.get(interval, [])
            buf.append([k['t'], k['o'], k['h'], k['l'], k['c']])
            # keep buffer within max length
            if len(buf) > BUFFER_MAX_LEN:
                buf.pop(0)
            self.klines_buffer[interval] = buf
            # prepare data dict for strategy step
            data_dict = {label: self.klines_buffer[label] for label in TIMEFRAMES}
            # run one evaluation step
            self._execute_step(data_dict)

    def _execute_step(self, data):
        """Run one cycle of strategy logic without loop"""
        # 1. Check emergency exit conditions first
        if self._check_emergency_exit(data):
            return
        
        signal = self._evaluate_entry(data)
        if signal in ['BUY','SELL']:
            # log detected signal
            self.log_messages.append(f"Signal {signal} detected")
            
            # Only execute trade if auto trading is enabled
            if self.auto_trading_enabled:
                # 3. Determine stop loss and take profit via ATR
                # Parse M3 data for ATR calculation
                m3 = data.get('M3', [])
                ts, opens, highs, lows, closes = self._parse_klines(m3)
                atr_vals = TechnicalIndicators.atr(highs, lows, closes, ATR_PERIOD)
                if not atr_vals:
                    return signal
                atr = atr_vals[-1]
                
                # Entry price from last close of M5
                m5 = data.get('M5', [])
                _, _, _, _, closes5 = self._parse_klines(m5)
                entry_price = closes5[-1] if closes5 else 0.0
                
                # Stop loss price
                sl_dist = atr * STOP_LOSS_ATR_MULTIPLIER
                if signal == 'BUY':
                    stop_loss = entry_price - sl_dist
                    take_profit = entry_price + sl_dist * RISK_REWARD_RATIO
                else:
                    stop_loss = entry_price + sl_dist
                    take_profit = entry_price - sl_dist * RISK_REWARD_RATIO
                    
                # 4. Calculate position size and leverage
                qty, lev = self._calculate_position_size(stop_loss, signal)
                
                # Place the actual trade
                self._place_trade(signal, qty, lev, entry_price, sl_dist)
                self.log_messages.append(f"Auto trade executed: {signal}")
            else:
                # Just log the signal without trading
                self.log_messages.append(f"Signal {signal} detected but auto trading disabled")
                
        return signal

    def _parse_klines(self, klines) -> tuple:
        """Convert raw klines into separate lists of timestamps, opens, highs, lows, closes"""
        ts = [int(candle[0]) for candle in klines]
        opens = [float(candle[1]) for candle in klines]
        highs = [float(candle[2]) for candle in klines]
        lows = [float(candle[3]) for candle in klines]
        closes = [float(candle[4]) for candle in klines]
        return ts, opens, highs, lows, closes

    def _evaluate_entry(self, data: dict) -> str:
        """Evaluate all entry filters and return 'BUY' or 'SELL' if conditions met, else ''"""
        # 1. Trend filter on H1 using EMA200 slope
        h1 = data.get('H1') or []
        if len(h1) < EMA_PERIOD_H1:
            return ''
        _, _, _, _, closes_h1 = self._parse_klines(h1)
        ema_h1 = TechnicalIndicators.ema(closes_h1, EMA_PERIOD_H1)
        slope_h1 = TechnicalIndicators.calculate_slope(ema_h1)
        trend_dir = 'BUY' if slope_h1 > 0 else 'SELL'

        # 2. Medium-term filter on M15
        m15 = data.get('M15') or []
        _, _, _, _, closes_m15 = self._parse_klines(m15)
        hma_m15 = TechnicalIndicators.hma(closes_m15, HMA_PERIOD_M15)
        if (trend_dir == 'BUY' and closes_m15[-1] <= hma_m15[-1]) or \
           (trend_dir == 'SELL' and closes_m15[-1] >= hma_m15[-1]):
            return ''

        # 3. Short-term filters on M5 and M3
        m5 = data.get('M5') or []
        m3 = data.get('M3') or []
        _, _, _, _, closes_m5 = self._parse_klines(m5)
        _, _, _, _, closes_m3 = self._parse_klines(m3)
        hma_m5 = TechnicalIndicators.hma(closes_m5, HMA_PERIOD_M5)
        hma_m3 = TechnicalIndicators.hma(closes_m3, HMA_PERIOD_M3)
        if (trend_dir == 'BUY' and (closes_m5[-1] <= hma_m5[-1] or closes_m3[-1] <= hma_m3[-1])) or \
           (trend_dir == 'SELL' and (closes_m5[-1] >= hma_m5[-1] or closes_m3[-1] >= hma_m3[-1])):
            return ''

        # 4. Momentum filter on M5: RSI and MACD histogram
        rsi_m5 = TechnicalIndicators.rsi(closes_m5, RSI_PERIOD)
        _, _, macd_hist = TechnicalIndicators.macd(closes_m5, MACD_FAST, MACD_SLOW, MACD_SIGNAL)
        if trend_dir == 'BUY':
            if rsi_m5[-1] <= 50 or macd_hist[-1] <= 0:
                return ''
        else:
            if rsi_m5[-1] >= 50 or macd_hist[-1] >= 0:
                return ''

        # 5. Divergence filter on M5
        div = TechnicalIndicators.detect_divergence(closes_m5, rsi_m5, DIVERGENCE_LOOKBACK)
        if (trend_dir == 'BUY' and div == 'BEARISH') or (trend_dir == 'SELL' and div == 'BULLISH'):
            return ''

        # All filters passed
        return trend_dir

    def _calculate_position_size(self, stop_loss_price: float, direction: str) -> tuple:
        """Calculate position size and leverage based on compound profit and risk"""
        # 1. Get current account equity
        bal_data = self.api.get_account_balance()
        equity = 0.0
        if isinstance(bal_data, list):
            for item in bal_data:
                if isinstance(item, dict):
                    try:
                        equity += float(item.get('balance', 0))
                    except Exception:
                        continue
        # 2. Use risk percentage
        risk_pct = float(os.getenv('RISK_PERCENTAGE', DEFAULT_RISK_PERCENTAGE)) / 100.0
        risk_amount = equity * risk_pct
        # 3. Determine stop loss distance
        klines = self.api.get_klines(self.symbol, TIMEFRAMES['M5'], limit=2) or []
        sl_dist = 0.0
        if isinstance(klines, list) and len(klines) >= 2:
            try:
                current_price = float(klines[-1][4])
                sl_dist = abs(current_price - stop_loss_price)
            except Exception:
                sl_dist = 0.0
        # 4. Position size in contracts
        quantity = (risk_amount / sl_dist) if sl_dist > 0 else 0.0
        # 5. Determine leverage
        leverage = DEFAULT_LEVERAGE_HIGH if direction == 'BUY' else DEFAULT_LEVERAGE_LOW
        return quantity, int(leverage)

    def _place_trade(self, side: str, quantity: float, leverage: int, entry_price: float, sl_dist: float):
        """Place a trade with partial profit and trailing stop via API"""
        # Get current capital before trade
        bal_data = self.api.get_account_balance()
        capital_before = 0.0
        if isinstance(bal_data, list):
            for item in bal_data:
                if isinstance(item, dict):
                    try:
                        capital_before += float(item.get('balance', 0))
                    except Exception:
                        continue
        
        # Calculate risk amount
        risk_pct = float(os.getenv('RISK_PERCENTAGE', DEFAULT_RISK_PERCENTAGE)) / 100.0
        risk_amount = capital_before * risk_pct
        
        # 1. Market entry
        entry_order = self.api.place_order(
            symbol=self.symbol,
            side=side,
            order_type='MARKET',
            quantity=quantity,
            leverage=leverage
        )
        
        # Enhanced logging as per prompt requirements
        import datetime
        current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        self.log_messages.append(f"═══ TRADE SIGNAL EXECUTED ═══")
        self.log_messages.append(f"Time: {current_time}")
        self.log_messages.append(f"Entry Price: {entry_price:.4f}")
        self.log_messages.append(f"Side: {side}")
        self.log_messages.append(f"Capital Before: ${capital_before:.2f}")
        self.log_messages.append(f"Risk Percentage: {risk_pct*100:.1f}%")
        self.log_messages.append(f"Risk Amount: ${risk_amount:.2f}")
        self.log_messages.append(f"Position Size: {quantity:.4f}")
        self.log_messages.append(f"Leverage: {leverage}x")
        self.log_messages.append(f"Order ID: {entry_order}")
        
        # Calculate stop loss and take profit prices
        if side == 'BUY':
            sl_price = entry_price - sl_dist
            tp1_price = entry_price + sl_dist * 1.0
            tp2_price = entry_price + sl_dist * RISK_REWARD_RATIO
        else:
            sl_price = entry_price + sl_dist
            tp1_price = entry_price - sl_dist * 1.0
            tp2_price = entry_price - sl_dist * RISK_REWARD_RATIO
        
        self.log_messages.append(f"Stop Loss: {sl_price:.4f}")
        self.log_messages.append(f"Take Profit 1: {tp1_price:.4f}")
        self.log_messages.append(f"Take Profit 2: {tp2_price:.4f}")
        
        # Log confirmed filters
        self.log_messages.append("Confirmed Filters:")
        self.log_messages.append("✓ H1 EMA200 trend filter")
        self.log_messages.append("✓ M15 HMA60 medium-term filter")
        self.log_messages.append("✓ M5/M3 HMA short-term filters")
        self.log_messages.append("✓ M5 RSI/MACD momentum filter")
        self.log_messages.append("✓ M5 Divergence filter")
        
        # 2. Calculate partial quantities
        qty1 = quantity * PARTIAL_PROFIT_1
        qty2 = quantity * PARTIAL_PROFIT_2
        qty3 = quantity - qty1 - qty2
        
        # 3. Determine profit prices and stop loss price
        if side == 'BUY':
            price1 = entry_price + sl_dist * 1.0
            price2 = entry_price + sl_dist * RISK_REWARD_RATIO
            sl_price = entry_price - sl_dist
            trailing_side = 'SELL'
        else:
            price1 = entry_price - sl_dist * 1.0
            price2 = entry_price - sl_dist * RISK_REWARD_RATIO
            sl_price = entry_price + sl_dist
            trailing_side = 'BUY'
        
        # 4. Place stop loss order
        sl_order = self.api.place_order(
            symbol=self.symbol,
            side='SELL' if side=='BUY' else 'BUY',
            order_type='STOP_MARKET',
            quantity=quantity,
            price=sl_price
        )
        
        # 5. Place first partial profit limit order
        tp1 = self.api.place_order(
            symbol=self.symbol,
            side='SELL' if side=='BUY' else 'BUY',
            order_type='LIMIT',
            quantity=qty1,
            price=price1
        )
        
        # 6. Place second partial profit limit order
        tp2 = self.api.place_order(
            symbol=self.symbol,
            side='SELL' if side=='BUY' else 'BUY',
            order_type='LIMIT',
            quantity=qty2,
            price=price2
        )
        
        # 7. Place trailing stop market for remaining quantity
        tp3 = self.api.place_order(
            symbol=self.symbol,
            side=trailing_side,
            order_type='TRAILING_STOP_MARKET',
            quantity=qty3,
            price=None  # callbackRate will be handled by API
        )
        
        self.log_messages.append(f"SL Order: {sl_order}")
        self.log_messages.append(f"TP1 Order: {tp1}")
        self.log_messages.append(f"TP2 Order: {tp2}")
        self.log_messages.append(f"Trailing Stop: {tp3}")
        self.log_messages.append("═══ END TRADE REPORT ═══")

    def _check_emergency_exit(self, data: dict) -> bool:
        """Check emergency exit conditions and close positions if needed"""
        import datetime
        
        # 1. Check time-based emergency exit (1 hour before low volatility)
        current_hour = datetime.datetime.now().hour
        from config import EMERGENCY_EXIT_HOURS
        if current_hour in EMERGENCY_EXIT_HOURS:
            self.log_messages.append("Emergency exit: Low volatility hours approaching")
            self._close_all_positions()
            return True
        
        # 2. Check M5 HMA50 emergency exit for existing positions
        position_info = self.api.get_position_info(self.symbol)
        if not position_info:
            return False
            
        # Handle both dict and list responses
        positions = position_info if isinstance(position_info, list) else [position_info]
        
        for position in positions:
            if isinstance(position, dict):
                pos_amount = float(position.get('positionAmt', '0'))
                if pos_amount == 0:
                    continue
                    
                # Get M5 data and HMA50
                m5 = data.get('M5', [])
                if len(m5) < 50:
                    continue
                    
                _, _, _, _, closes_m5 = self._parse_klines(m5)
                hma_m5 = TechnicalIndicators.hma(closes_m5, HMA_PERIOD_M5)
                
                # Check emergency exit conditions
                current_price = closes_m5[-1]
                hma_current = hma_m5[-1]
                
                # Long position: exit if price closes below HMA50
                if pos_amount > 0 and current_price < hma_current:
                    self.log_messages.append("Emergency exit: Long position below HMA50")
                    self.api.close_position(self.symbol)
                    return True
                    
                # Short position: exit if price closes above HMA50
                if pos_amount < 0 and current_price > hma_current:
                    self.log_messages.append("Emergency exit: Short position above HMA50")
                    self.api.close_position(self.symbol)
                    return True
        
        return False
    
    def _close_all_positions(self):
        """Close all open positions"""
        try:
            result = self.api.close_position(self.symbol)
            if result:
                self.log_messages.append(f"All positions closed: {result}")
            else:
                self.log_messages.append("No positions to close")
        except Exception as e:
            self.log_messages.append(f"Error closing positions: {e}")
