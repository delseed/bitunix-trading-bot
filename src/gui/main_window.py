import tkinter as tk
from tkinter import ttk
import threading
import time
import os
import asyncio
from ..api.bitunix_client import BitunixAPI

class MainWindow:
    def __init__(self, strategy=None):
        # Initialize API and strategy
        self.api = BitunixAPI()
        
        if strategy is None:
            # Simple TradingStrategy class for basic operations
            class SimpleTradingStrategy:
                def __init__(self, api, symbol="BTCUSDT"):
                    self.api = api
                    self.symbol = symbol
                    self.running = False
                    self.auto_trading_enabled = False
                    self.gui_callback = None
                    self.emergency_stop = False
                    self.log_messages = []

                def start(self):
                    """Start strategy"""
                    self.running = True

                def start_real_time_monitoring(self):
                    """Start real-time monitoring"""
                    print(f"Started monitoring {self.symbol}")

                def set_auto_trading(self, enabled):
                    self.auto_trading_enabled = enabled

                def set_gui_callback(self, callback):
                    self.gui_callback = callback

                def stop(self):
                    self.running = False

                def async_start(self):
                    self.running = True

                def get_current_price(self):
                    try:
                        # Use synchronous wrapper method
                        result = self.api.sync_get_ticker_price([self.symbol])
                        if result.get("code") == 0:
                            tickers = result.get("data", [])
                            if tickers:
                                price = float(tickers[0]["lastPrice"])
                                return price
                        return None
                    except Exception as e:
                        print(f"Get current price error: {e}")
                        return None

                def get_balance(self):
                    try:
                        # Use synchronous wrapper method
                        result = self.api.sync_get_balance()
                        if result.get("code") == 0:
                            balance_data = result.get("data", {})
                            available = float(balance_data.get("available", "0"))
                            return available
                        return 0.0
                    except Exception as e:
                        print(f"Get balance error: {e}")
                        return 0.0

                def close_all_positions(self):
                    try:
                        loop = asyncio.new_event_loop()
                        asyncio.set_event_loop(loop)
                        result = loop.run_until_complete(self.api.close_all_positions())
                        loop.close()
                        return result.get("code") == 0
                    except Exception as e:
                        print(f"Close positions error: {e}")
                        return False

                def place_manual_trade(self, side, amount=0.01):
                    try:
                        loop = asyncio.new_event_loop()
                        asyncio.set_event_loop(loop)
                        
                        current_price = self.get_current_price()
                        if not current_price:
                            return {"success": False, "message": "Could not get current price"}
                        
                        if side.upper() == "BUY":
                            price = current_price * 1.001
                        else:
                            price = current_price * 0.999
                        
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
                    try:
                        # Create new event loop for this thread
                        try:
                            loop = asyncio.get_event_loop()
                            if loop.is_closed():
                                raise RuntimeError("Event loop is closed")
                        except RuntimeError:
                            loop = asyncio.new_event_loop()
                            asyncio.set_event_loop(loop)
                        
                        result = loop.run_until_complete(self.api.get_ticker_price([self.symbol]))
                        if result.get("code") == 0:
                            tickers = result.get("data", [])
                            if tickers:
                                price = float(tickers[0]["lastPrice"])
                                return {"success": True, "price": price, "message": "API connection successful"}
                        return {"success": False, "message": "Failed to get price data"}
                    except Exception as e:
                        print(f"API test error: {e}")
                        return {"success": False, "message": f"Connection error: {str(e)}"}

            self.strategy = SimpleTradingStrategy(self.api)
        else:
            self.strategy = strategy
            
        self.window = tk.Tk()
        self._build_ui()

    def _build_ui(self):
        # Main window settings
        self.window.title("CryptoScalper AI")
        self.window.geometry("1200x700")
        # Configure grid
        self.window.columnconfigure(0, weight=1)
        self.window.columnconfigure(1, weight=2)
        self.window.columnconfigure(2, weight=1)
        self.window.rowconfigure(1, weight=1)

        # Control Panel Frame
        control = ttk.LabelFrame(self.window, text="Control Panel")
        control.grid(row=0, column=0, sticky='nsew', padx=5, pady=5)
        # Start/Stop buttons
        ttk.Button(control, text="Start Bot", command=self._start).grid(row=0, column=0, padx=5, pady=5)
        ttk.Button(control, text="Stop Bot", command=self._stop).grid(row=0, column=1, padx=5, pady=5)
        # Status and Uptime
        self.status_label = ttk.Label(control, text="Status: Stopped")
        self.status_label.grid(row=1, column=0, columnspan=2, sticky='w', padx=5)
        self.uptime_label = ttk.Label(control, text="Uptime: 00:00:00")
        self.uptime_label.grid(row=2, column=0, columnspan=2, sticky='w', padx=5)
        # Capital and PnL
        self.capital_label = ttk.Label(control, text="Capital: $0.00")
        self.capital_label.grid(row=3, column=0, columnspan=2, sticky='w', padx=5)
        self.pnl_label = ttk.Label(control, text="Total PnL: $0.00")
        self.pnl_label.grid(row=4, column=0, columnspan=2, sticky='w', padx=5)

        # Trading Controls
        trade_frame = ttk.LabelFrame(control, text="Trading Controls")
        trade_frame.grid(row=5, column=0, columnspan=2, sticky='ew', padx=5, pady=5)
        
        # Manual trade buttons
        ttk.Button(trade_frame, text="Test Buy", command=lambda: self._manual_trade('BUY')).grid(row=0, column=0, padx=2, pady=2)
        ttk.Button(trade_frame, text="Test Sell", command=lambda: self._manual_trade('SELL')).grid(row=0, column=1, padx=2, pady=2)
        ttk.Button(trade_frame, text="Close All", command=self._close_all_positions).grid(row=0, column=2, padx=2, pady=2)
        
        # Auto trading toggle
        self.auto_trading_var = tk.BooleanVar()
        ttk.Checkbutton(trade_frame, text="Auto Trading", variable=self.auto_trading_var, 
                       command=self._toggle_auto_trading).grid(row=1, column=0, columnspan=3, pady=2)

        # Strategy Configuration Notebook
        config_frame = ttk.LabelFrame(self.window, text="Strategy Configuration")
        config_frame.grid(row=1, column=0, sticky='nsew', padx=5, pady=5)
        notebook = ttk.Notebook(config_frame)
        notebook.pack(fill='both', expand=True)
        # API Tab
        api_tab = ttk.Frame(notebook)
        notebook.add(api_tab, text="API")
        
        # API Key fields
        ttk.Label(api_tab, text="Bitunix API Key:").grid(row=0, column=0, sticky='w', padx=5, pady=5)
        self.api_key_entry = ttk.Entry(api_tab, width=40, show='*')
        self.api_key_entry.grid(row=0, column=1, padx=5, pady=5, sticky='ew')
        
        ttk.Label(api_tab, text="Bitunix Secret Key:").grid(row=1, column=0, sticky='w', padx=5, pady=5)
        self.secret_key_entry = ttk.Entry(api_tab, width=40, show='*')
        self.secret_key_entry.grid(row=1, column=1, padx=5, pady=5, sticky='ew')
        
        # Symbol Selection
        ttk.Label(api_tab, text="Trading Symbol:").grid(row=2, column=0, sticky='w', padx=5, pady=5)
        self.symbol_var = tk.StringVar(value="BTCUSDT")
        symbol_combo = ttk.Combobox(api_tab, textvariable=self.symbol_var, width=15)
        symbol_combo['values'] = ('BTCUSDT', 'ETHUSDT', 'ADAUSDT', 'DOTUSDT', 'LINKUSDT', 'LTCUSDT', 'XRPUSDT', 'SOLUSDT', 'AVAXUSDT', 'MATICUSDT')
        symbol_combo.grid(row=2, column=1, sticky='w', padx=5, pady=5)
        symbol_combo.bind('<<ComboboxSelected>>', self._on_symbol_change)
        
        # Show/Hide password buttons
        self.show_api_var = tk.BooleanVar()
        ttk.Checkbutton(api_tab, text="Show API Keys", variable=self.show_api_var, 
                       command=self._toggle_api_visibility).grid(row=3, column=1, sticky='w', padx=5, pady=2)
        
        # Save and Test buttons
        button_frame = ttk.Frame(api_tab)
        button_frame.grid(row=4, column=0, columnspan=2, pady=10)
        ttk.Button(button_frame, text="Save API Keys", command=self._save_api_keys).pack(side='left', padx=5)
        ttk.Button(button_frame, text="Test Connection", command=self._test_connection).pack(side='left', padx=5)
        
        # Connection status
        self.connection_status = ttk.Label(api_tab, text="Status: Not connected", foreground='red')
        self.connection_status.grid(row=5, column=0, columnspan=2, pady=5)
        
        # Risk Settings in API tab
        ttk.Separator(api_tab, orient='horizontal').grid(row=6, column=0, columnspan=2, sticky='ew', pady=10)
        ttk.Label(api_tab, text="Risk Settings:").grid(row=7, column=0, sticky='w', padx=5, pady=5)
        
        risk_frame = ttk.Frame(api_tab)
        risk_frame.grid(row=8, column=0, columnspan=2, pady=5)
        ttk.Label(risk_frame, text="Risk %:").pack(side='left', padx=5)
        self.risk_entry = ttk.Entry(risk_frame, width=10)
        self.risk_entry.pack(side='left', padx=5)
        self.risk_entry.insert(0, "0.5")
        
        api_tab.columnconfigure(1, weight=1)
        
        # Load saved API keys on startup
        self._load_api_keys()
        
        # AI Tab
        ai_tab = ttk.Frame(notebook)
        notebook.add(ai_tab, text="AI")
        
        ttk.Label(ai_tab, text="AI Analysis Settings:").grid(row=0, column=0, sticky='w', padx=5, pady=5)
        
        # Sentiment analysis toggle
        self.sentiment_enabled = tk.BooleanVar(value=True)
        ttk.Checkbutton(ai_tab, text="Enable Sentiment Analysis", 
                       variable=self.sentiment_enabled).grid(row=1, column=0, sticky='w', padx=5, pady=2)
        
        # Signal strength threshold
        ttk.Label(ai_tab, text="Signal Strength Threshold:").grid(row=2, column=0, sticky='w', padx=5, pady=5)
        self.signal_threshold = tk.DoubleVar(value=0.7)
        ttk.Scale(ai_tab, from_=0.1, to=1.0, variable=self.signal_threshold, 
                 orient='horizontal').grid(row=2, column=1, sticky='ew', padx=5, pady=5)
        
        # Current AI status
        self.ai_status = ttk.Label(ai_tab, text="AI Status: Active", foreground='green')
        self.ai_status.grid(row=3, column=0, columnspan=2, pady=10)
        
        ai_tab.columnconfigure(1, weight=1)
        
        # Filters Tab
        filters_tab = ttk.Frame(notebook)
        notebook.add(filters_tab, text="Filters")
        
        ttk.Label(filters_tab, text="Multi-Timeframe Filters:").grid(row=0, column=0, sticky='w', padx=5, pady=5)
        
        # Timeframe filter checkboxes
        self.h1_filter = tk.BooleanVar(value=True)
        ttk.Checkbutton(filters_tab, text="H1 Trend Filter", 
                       variable=self.h1_filter).grid(row=1, column=0, sticky='w', padx=5, pady=2)
        
        self.m15_filter = tk.BooleanVar(value=True)
        ttk.Checkbutton(filters_tab, text="M15 Medium-term Filter", 
                       variable=self.m15_filter).grid(row=2, column=0, sticky='w', padx=5, pady=2)
        
        self.m5_filter = tk.BooleanVar(value=True)
        ttk.Checkbutton(filters_tab, text="M5 Short-term Filter", 
                       variable=self.m5_filter).grid(row=3, column=0, sticky='w', padx=5, pady=2)
        
        # Volume filter
        ttk.Label(filters_tab, text="Min Volume (24h):").grid(row=4, column=0, sticky='w', padx=5, pady=5)
        self.volume_filter = ttk.Entry(filters_tab, width=20)
        self.volume_filter.grid(row=4, column=1, padx=5, pady=5, sticky='ew')
        self.volume_filter.insert(0, "1000000")
        
        filters_tab.columnconfigure(1, weight=1)
        
        # Risk Tab
        risk_tab = ttk.Frame(notebook)
        notebook.add(risk_tab, text="Risk")
        
        ttk.Label(risk_tab, text="Risk Management Settings:").grid(row=0, column=0, sticky='w', padx=5, pady=5)
        
        # Leverage settings
        ttk.Label(risk_tab, text="Leverage Range:").grid(row=1, column=0, sticky='w', padx=5, pady=5)
        lev_frame = ttk.Frame(risk_tab)
        lev_frame.grid(row=1, column=1, sticky='ew', padx=5, pady=5)
        
        ttk.Label(lev_frame, text="Min:").pack(side='left')
        self.min_leverage = ttk.Entry(lev_frame, width=5)
        self.min_leverage.pack(side='left', padx=2)
        self.min_leverage.insert(0, "5")
        
        ttk.Label(lev_frame, text="Max:").pack(side='left', padx=(10,0))
        self.max_leverage = ttk.Entry(lev_frame, width=5)
        self.max_leverage.pack(side='left', padx=2)
        self.max_leverage.insert(0, "10")
        
        # Stop loss and take profit
        ttk.Label(risk_tab, text="Stop Loss %:").grid(row=2, column=0, sticky='w', padx=5, pady=5)
        self.stop_loss = ttk.Entry(risk_tab, width=10)
        self.stop_loss.grid(row=2, column=1, sticky='w', padx=5, pady=5)
        self.stop_loss.insert(0, "1.0")
        
        ttk.Label(risk_tab, text="Take Profit %:").grid(row=3, column=0, sticky='w', padx=5, pady=5)
        self.take_profit = ttk.Entry(risk_tab, width=10)
        self.take_profit.grid(row=3, column=1, sticky='w', padx=5, pady=5)
        self.take_profit.insert(0, "1.2")
        
        # Max concurrent trades
        ttk.Label(risk_tab, text="Max Concurrent Trades:").grid(row=4, column=0, sticky='w', padx=5, pady=5)
        self.max_trades = ttk.Entry(risk_tab, width=10)
        self.max_trades.grid(row=4, column=1, sticky='w', padx=5, pady=5)
        self.max_trades.insert(0, "3")
        
        # Emergency stop
        self.emergency_stop = tk.BooleanVar()
        ttk.Checkbutton(risk_tab, text="Emergency Stop (Stop all trading)", 
                       variable=self.emergency_stop, 
                       command=self._emergency_stop).grid(row=5, column=0, columnspan=2, pady=10)
        
        risk_tab.columnconfigure(1, weight=1)

        # Market View Frame
        market = ttk.LabelFrame(self.window, text="Market View")
        market.grid(row=0, column=1, rowspan=2, sticky='nsew', padx=5, pady=5)
        # Price display
        self.price_label = ttk.Label(market, text="Loading...", font=("Helvetica", 36))
        self.price_label.pack(pady=10)
        
        # Chart canvas with basic price visualization
        self.chart_canvas = tk.Canvas(market, width=600, height=300, bg='#1e1e1e')
        self.chart_canvas.pack(pady=5)
        
        # Initialize price history for chart
        self.price_history = []
        self.max_price_points = 50
        
        # Draw initial chart grid
        self._draw_chart_grid()
        
        # Timeframe status with colored indicators
        tf_frame = ttk.Frame(market)
        tf_frame.pack(pady=5)
        
        self.tf_indicators = {}
        for i, tf in enumerate(['H1', 'M15', 'M5']):
            frame = ttk.Frame(tf_frame)
            frame.pack(side='left', padx=10)
            
            # Timeframe label
            ttk.Label(frame, text=tf, font=("Helvetica", 10, "bold")).pack()
            
            # Status indicator (colored circle)
            indicator_canvas = tk.Canvas(frame, width=20, height=20, highlightthickness=0)
            indicator_canvas.pack()
            
            # Draw circle indicator
            circle = indicator_canvas.create_oval(2, 2, 18, 18, fill='gray', outline='white')
            self.tf_indicators[tf] = {'canvas': indicator_canvas, 'circle': circle}

    def _draw_chart_grid(self):
        """Draw chart grid and labels"""
        canvas = self.chart_canvas
        canvas.delete("all")
        
        width = 600
        height = 300
        
        # Grid lines
        for i in range(0, width, 50):
            canvas.create_line(i, 0, i, height, fill='#333333', width=1)
        for i in range(0, height, 30):
            canvas.create_line(0, i, width, i, fill='#333333', width=1)
        
        # Center line
        canvas.create_line(0, height//2, width, height//2, fill='#666666', width=2)
        
        # Labels
        canvas.create_text(10, 10, text="Price Chart", fill='white', anchor='nw')
        canvas.create_text(width-10, height-10, text="Time →", fill='white', anchor='se')

    def _update_chart(self, price):
        """Update the price chart with new price data"""
        try:
            self.price_history.append(float(price))
            
            # Keep only recent prices
            if len(self.price_history) > self.max_price_points:
                self.price_history.pop(0)
            
            if len(self.price_history) < 2:
                return
                
            # Clear previous price line
            self.chart_canvas.delete("price_line")
            
            # Calculate chart dimensions
            width = 600
            height = 300
            margin = 20
            
            # Find price range
            min_price = min(self.price_history)
            max_price = max(self.price_history)
            price_range = max_price - min_price
            
            if price_range == 0:
                price_range = 1  # Avoid division by zero
            
            # Draw price line
            points = []
            for i, p in enumerate(self.price_history):
                x = margin + (i * (width - 2*margin) / max(len(self.price_history)-1, 1))
                y = height - margin - ((p - min_price) / price_range) * (height - 2*margin)
                points.extend([x, y])
            
            if len(points) >= 4:  # Need at least 2 points
                self.chart_canvas.create_line(points, fill='#00ff00', width=2, tags="price_line", smooth=True)
            
            # Update price labels
            self.chart_canvas.delete("price_labels")
            self.chart_canvas.create_text(width-10, margin, text=f"${max_price:.2f}", 
                                        fill='white', anchor='ne', tags="price_labels")
            self.chart_canvas.create_text(width-10, height-margin, text=f"${min_price:.2f}", 
                                        fill='white', anchor='se', tags="price_labels")
                                        
        except Exception as e:
            print(f"Chart update error: {e}")

    def _update_timeframe_indicators(self):
        """Update timeframe indicators based on strategy status"""
        try:
            if hasattr(self.strategy, 'running') and self.strategy.running:
                # Update indicators based on strategy data
                for tf in ['H1', 'M15', 'M5']:
                    indicator = self.tf_indicators.get(tf)
                    if indicator:
                        # Green if data available, red if not
                        if hasattr(self.strategy, 'klines_buffer') and tf in self.strategy.klines_buffer:
                            buffer = self.strategy.klines_buffer[tf]
                            color = '#00ff00' if buffer else '#ff0000'
                        else:
                            color = '#ffff00'  # Yellow for pending
                        
                        indicator['canvas'].itemconfig(indicator['circle'], fill=color)
            else:
                # Gray when not running
                for tf in ['H1', 'M15', 'M5']:
                    indicator = self.tf_indicators.get(tf)
                    if indicator:
                        indicator['canvas'].itemconfig(indicator['circle'], fill='gray')
                        
        except Exception as e:
            print(f"Timeframe indicator error: {e}")

        # AI Sentiment Analysis Frame
        sentiment = ttk.LabelFrame(self.window, text="AI Sentiment Analysis")
        sentiment.grid(row=0, column=2, rowspan=2, sticky='nsew', padx=5, pady=5)
        ttk.Label(sentiment, text="Sentiment Summary:").pack(anchor='w', padx=5, pady=5)
        self.sentiment_text = tk.Text(sentiment, height=10, wrap='word')
        self.sentiment_text.insert('end', 'Loading...')
        self.sentiment_text.config(state='disabled')
        self.sentiment_text.pack(fill='both', expand=True, padx=5, pady=5)

        # Trade History Frame
        history = ttk.LabelFrame(self.window, text="Trade History")
        history.grid(row=2, column=0, columnspan=3, sticky='nsew', padx=5, pady=5)
        cols = ("Time", "Symbol", "Side", "Entry", "Size", "Lev", "Capital Before", "PnL", "Capital After")
        self.history_table = ttk.Treeview(history, columns=cols, show='headings', height=8)
        for c in cols:
            self.history_table.heading(c, text=c)
            self.history_table.column(c, width=100)
        self.history_table.pack(fill='both', expand=True)

        # Start log updater thread
        threading.Thread(target=self._update_logs, daemon=True).start()

    def _start(self):
        # Check if API keys are set
        api_key = self.api_key_entry.get().strip()
        secret_key = self.secret_key_entry.get().strip()
        
        if not api_key or not secret_key:
            self.connection_status.config(text="⚠️ Please enter API keys first!", foreground='orange')
            return
        
        # Save API keys before starting
        self._save_api_keys()
        
        # Update strategy with current symbol and API credentials
        current_symbol = self.symbol_var.get()
        self.strategy.symbol = current_symbol
        self.strategy.api.update_credentials(api_key, secret_key)
        
        print(f"Starting bot for {current_symbol} with updated credentials")
        
        # Set GUI callback for real-time updates
        if hasattr(self.strategy, 'set_gui_callback'):
            self.strategy.set_gui_callback(self._handle_strategy_callback)
        
        # Start strategy
        self.strategy.start()
        
        # Start real-time monitoring if available
        if hasattr(self.strategy, 'start_real_time_monitoring'):
            self.strategy.start_real_time_monitoring()
        
        self.status_label.config(text="Status: Running")
        self.connection_status.config(text=f"✓ Bot running for {current_symbol}", foreground='green')
        
        # Update sentiment display
        self.sentiment_text.config(state='normal')
        self.sentiment_text.insert('end', f"🚀 Bot started for {current_symbol}\n")
        self.sentiment_text.see('end')
        self.sentiment_text.config(state='disabled')

    def _handle_strategy_callback(self, event_type, data):
        """Handle callbacks from strategy for real-time updates"""
        try:
            if event_type == 'price_update':
                price = data.get('price', 0)
                self.price_label.config(text=f"${price:,.2f}")
                
                # Update chart with new price
                self._update_chart(price)
                
                # Update price in sentiment tab too
                self.sentiment_text.config(state='normal')
                self.sentiment_text.insert('end', f"💰 Current price: ${price:,.2f}\n")
                self.sentiment_text.see('end')
                self.sentiment_text.config(state='disabled')
                
            elif event_type == 'signal_generated':
                action = data.get('action', 'UNKNOWN')
                price = data.get('price', 0)
                
                # Log signal in sentiment tab
                self.sentiment_text.config(state='normal')
                self.sentiment_text.insert('end', f"🎯 Signal: {action} at ${price:,.2f}\n")
                self.sentiment_text.see('end')
                self.sentiment_text.config(state='disabled')
                
        except Exception as e:
            print(f"Strategy callback error: {e}")

    def _stop(self):
        self.strategy.stop()
        self.status_label.config(text="Status: Stopped")
    
    def _emergency_stop(self):
        """Emergency stop all trading activities"""
        if self.emergency_stop.get():
            print("🚨 EMERGENCY STOP ACTIVATED!")
            self.strategy.emergency_stop = True
            self._stop()
            self.connection_status.config(text="🚨 EMERGENCY STOP", foreground='red')
        else:
            print("Emergency stop deactivated")
            self.strategy.emergency_stop = False
    
    def _on_symbol_change(self, event=None):
        """Handle symbol change"""
        new_symbol = self.symbol_var.get()
        print(f"Symbol changed to: {new_symbol}")
        
        # Reset chart and price for new symbol
        self.price_history = []
        self._draw_chart_grid()
        self.price_label.config(text="Loading...")
        
        # Update strategy symbol
        if hasattr(self.strategy, 'symbol'):
            self.strategy.symbol = new_symbol
            self.sentiment_text.config(state='normal')
            self.sentiment_text.insert('end', f"📈 Trading symbol changed to {new_symbol}\n")
            self.sentiment_text.see('end')
            self.sentiment_text.config(state='disabled')
        
        # Get initial price for new symbol
        self._get_initial_price(new_symbol)

    def _get_initial_price(self, symbol):
        """Get initial price for a symbol"""
        print(f"🔍 Getting initial price for {symbol}")
        try:
            if hasattr(self.strategy, 'api') and self.strategy.api:
                api_key = self.api_key_entry.get().strip()
                secret_key = self.secret_key_entry.get().strip()
                
                if api_key and secret_key:
                    print(f"  📡 Updating credentials and fetching price...")
                    self.strategy.api.update_credentials(api_key, secret_key)
                    
                    # Use the strategy's get_current_price method which handles async properly
                    price = self.strategy.get_current_price()
                    if price:
                        self.price_label.config(text=f"${price:.2f}")
                        self._update_chart(price)
                        print(f"✅ Initial price for {symbol}: ${price:.2f}")
                        return
                        
                print(f"⚠️ No API credentials provided")
                self.price_label.config(text="Enter API keys")
            else:
                self.price_label.config(text="Loading...")
        except Exception as e:
            print(f"❌ Error getting initial price: {e}")
            self.price_label.config(text="Price Error")

    def _update_logs(self):
        while True:
            try:
                # Display new log messages
                if hasattr(self.strategy, 'log_messages'):
                    while self.strategy.log_messages:
                        msg = self.strategy.log_messages.pop(0)
                        # Insert log message into the Text widget
                        self.sentiment_text.config(state='normal')
                        self.sentiment_text.insert('end', msg + '\n')
                        self.sentiment_text.see('end')
                        self.sentiment_text.config(state='disabled')
                
                # Update capital and PnL - Run regardless of strategy running status
                try:
                    api_key = self.api_key_entry.get().strip()
                    secret_key = self.secret_key_entry.get().strip()
                    
                    if api_key and secret_key and hasattr(self.strategy, 'api'):
                        # Ensure API credentials are current
                        self.strategy.api.update_credentials(api_key, secret_key)
                        
                        # Try to get balance
                        bal_data = self.strategy.api.get_account_balance()
                        capital = 0.0
                        
                        # Handle Bitunix API response format: {"code": 0, "data": [...], "msg": "..."}
                        if isinstance(bal_data, dict) and 'data' in bal_data:
                            data_list = bal_data['data']
                            print(f"🔍 Balance data list: {data_list}")
                            if isinstance(data_list, list):
                                for item in data_list:
                                    if isinstance(item, dict):
                                        # Bitunix returns 'available' field for USDT balance
                                        available = float(item.get('available', 0))
                                        margin_coin = item.get('marginCoin', '')
                                        
                                        print(f"  💰 Found item: {margin_coin} = {available}")
                                        
                                        # Show USDT balance specifically
                                        if margin_coin == 'USDT' and available > 0:
                                            capital += available
                                            print(f"✓ Added USDT balance: {available}")
                                        
                                        # Also check for other potential balance fields
                                        for balance_field in ['balance', 'walletBalance', 'totalWalletBalance']:
                                            if balance_field in item:
                                                balance_val = float(item.get(balance_field, 0))
                                                if balance_val > capital:
                                                    capital = balance_val
                                                    print(f"✓ Updated capital from {balance_field}: {balance_val}")
                                                    
                        # If no capital found in data list, check if the response itself contains balance
                        elif isinstance(bal_data, dict):
                            print(f"🔍 Checking root balance fields in: {list(bal_data.keys())}")
                            for balance_field in ['available', 'balance', 'walletBalance', 'totalWalletBalance']:
                                if balance_field in bal_data:
                                    capital = float(bal_data.get(balance_field, 0))
                                    print(f"✓ Found capital in root response {balance_field}: {capital}")
                                    break
                                        
                        if capital > 0:
                            self.capital_label.config(text=f"Capital: ${capital:.2f}")
                            print(f"✅ Capital updated: ${capital:.2f}")
                        else:
                            print("❌ No capital found in response")
                            print(f"Raw balance data: {bal_data}")
                            self.capital_label.config(text="Capital: $0.00 (Check API)")
                            
                except Exception as e:
                    print(f"Error updating balance: {e}")
                
                # Update timeframe indicators
                self._update_timeframe_indicators()
                
                # Update price if strategy is running and has data
                if self.strategy.running:
                    try:
                        # Try to get real-time price from API
                        current_symbol = self.symbol_var.get()
                        if hasattr(self.strategy, 'api') and self.strategy.api:
                            # Get current ticker price
                            current_price = self.strategy.api.get_ticker_price(current_symbol)
                            if current_price:
                                self.price_label.config(text=f"${current_price:.2f}")
                                self._update_chart(current_price)
                                print(f"Price updated: {current_symbol} = ${current_price:.2f}")
                            else:
                                # Fallback to buffer data
                                if hasattr(self.strategy, 'klines_buffer') and 'M5' in self.strategy.klines_buffer:
                                    buffer = self.strategy.klines_buffer['M5']
                                    if buffer:
                                        current_price = float(buffer[-1][4])  # close price
                                        self.price_label.config(text=f"${current_price:.2f}")
                                        self._update_chart(current_price)
                    except Exception as e:
                        print(f"Error updating price: {e}")
                else:
                    # Even if strategy is not running, try to get current price for display
                    try:
                        current_symbol = self.symbol_var.get()
                        if hasattr(self.strategy, 'api') and self.strategy.api:
                            api_key = self.api_key_entry.get().strip()
                            secret_key = self.secret_key_entry.get().strip()
                            
                            if api_key and secret_key:
                                self.strategy.api.update_credentials(api_key, secret_key)
                                current_price = self.strategy.api.get_ticker_price(current_symbol)
                                if current_price:
                                    self.price_label.config(text=f"${current_price:.2f}")
                                    self._update_chart(current_price)
                    except Exception as e:
                        print(f"Error getting price: {e}")
                
                # Check connection status periodically
                try:
                    if hasattr(self.strategy, 'api') and self.strategy.api:
                        api_key = self.api_key_entry.get().strip()
                        secret_key = self.secret_key_entry.get().strip()
                        
                        if api_key and secret_key:
                            # Update API credentials in case they changed
                            self.strategy.api.update_credentials(api_key, secret_key)
                            
                            # Test connection periodically
                            if self.strategy.api.test_connection():
                                self.connection_status.config(text="✅ Connected to Bitunix", foreground='green')
                            else:
                                self.connection_status.config(text="❌ Connection Lost", foreground='red')
                except Exception as e:
                    print(f"Connection check error: {e}")
                
                time.sleep(1)
                
            except Exception as e:
                print(f"GUI update error: {e}")
                time.sleep(1)

    def run(self):
        # Initialize chart
        self._draw_chart_grid()
        
        # Start main GUI loop first
        self.window.after(1000, self._delayed_initialization)  # Call after 1 second
        self.window.mainloop()

    def _delayed_initialization(self):
        """Initialize features after GUI is fully loaded"""
        try:
            # Get initial price for selected symbol
            selected_symbol = self.symbol_var.get()
            self._get_initial_price(selected_symbol)
            
            # Update sentiment text with welcome message
            if hasattr(self, 'sentiment_text'):
                self.sentiment_text.config(state='normal')
                self.sentiment_text.insert('end', f"🚀 Welcome to Bitunix Scalping Bot\n")
                self.sentiment_text.insert('end', f"📊 Selected symbol: {selected_symbol}\n")
                self.sentiment_text.insert('end', f"⚠️ Please enter API keys and test connection\n")
                if hasattr(self.strategy.api, 'simulation_mode') and self.strategy.api.simulation_mode:
                    self.sentiment_text.insert('end', f"🔄 Currently running in SIMULATION mode\n")
                self.sentiment_text.see('end')
                self.sentiment_text.config(state='disabled')
        except Exception as e:
            print(f"Delayed initialization error: {e}")

    def _manual_trade(self, side):
        """Execute a manual test trade"""
        try:
            # Use async wrapper for API calls
            import asyncio
            result = asyncio.run(self._async_manual_trade(side))
            return result
        except Exception as e:
            if hasattr(self, 'sentiment_text'):
                self.sentiment_text.config(state='normal')
                self.sentiment_text.insert('end', f"❌ Manual trade error: {e}\n")
                self.sentiment_text.see('end')
                self.sentiment_text.config(state='disabled')
            print(f"Manual trade error: {e}")

    async def _async_manual_trade(self, side):
        """Async version of manual trade"""
        try:
            api_key = self.api_key_entry.get().strip()
            secret_key = self.secret_key_entry.get().strip()
            symbol = self.symbol_var.get()
            
            # Update API credentials if provided
            if api_key and secret_key:
                self.strategy.api.api_key = api_key
                self.strategy.api.secret_key = secret_key
                self.strategy.api.set_simulation_mode(False)  # Try real API
            else:
                # Use simulation mode if no credentials
                self.strategy.api.set_simulation_mode(True)
                if hasattr(self, 'sentiment_text'):
                    self.sentiment_text.config(state='normal')
                    self.sentiment_text.insert('end', f"⚠️ No API keys - using simulation mode\n")
                    self.sentiment_text.see('end')
                    self.sentiment_text.config(state='disabled')
            
            # Get current price
            ticker_result = await self.strategy.api.get_ticker_price([symbol])
            if ticker_result.get("code") != 0:
                self.connection_status.config(text="❌ Could not get current price", foreground='red')
                return
            
            tickers = ticker_result.get("data", [])
            current_price = float(tickers[0]["lastPrice"]) if tickers else None
            
            if not current_price:
                self.connection_status.config(text="❌ Invalid price data", foreground='red')
                return
            
            # Calculate test order size (small amount)
            test_size = 0.001  # Minimum test size
            leverage = 5  # Conservative leverage for test
            
            # Place test order
            order_result = await self.strategy.api.place_order(
                symbol=symbol,
                side=side,
                quantity=test_size,
                order_type="MARKET",
                trade_side="OPEN",
                leverage=leverage
            )
            
            if order_result.get("code") == 0:
                order_data = order_result.get("data", {})
                order_id = order_data.get("orderId", "Unknown")
                
                message = f"✅ {side} order placed successfully!\n"
                message += f"   Symbol: {symbol}\n"
                message += f"   Size: {test_size}\n" 
                message += f"   Price: ${current_price:.4f}\n"
                message += f"   Order ID: {order_id}\n"
                
                self.connection_status.config(text="✅ Test trade successful", foreground='green')
                
                if hasattr(self, 'sentiment_text'):
                    self.sentiment_text.config(state='normal')
                    self.sentiment_text.insert('end', message)
                    self.sentiment_text.see('end')
                    self.sentiment_text.config(state='disabled')
            else:
                error_msg = order_result.get("msg", "Unknown error")
                message = f"❌ {side} order failed: {error_msg}\n"
                
                self.connection_status.config(text=f"❌ Trade failed: {error_msg}", foreground='red')
                
                if hasattr(self, 'sentiment_text'):
                    self.sentiment_text.config(state='normal')
                    self.sentiment_text.insert('end', message)
                    self.sentiment_text.see('end')
                    self.sentiment_text.config(state='disabled')
                    
        except Exception as e:
            error_msg = f"❌ Trade error: {str(e)}\n"
            self.connection_status.config(text="❌ Trade error", foreground='red')
            
            if hasattr(self, 'sentiment_text'):
                self.sentiment_text.config(state='normal')
                self.sentiment_text.insert('end', error_msg)
                self.sentiment_text.see('end')
                self.sentiment_text.config(state='disabled')
            
            print(f"Async manual trade error: {e}")

    def _test_connection(self):
        """Test API connection"""
        try:
            self.connection_status.config(text="🔄 Testing connection...", foreground='blue')
            
            api_key = self.api_key_entry.get().strip()
            secret_key = self.secret_key_entry.get().strip()
            
            # Update API credentials if provided
            if api_key and secret_key:
                self.strategy.api.api_key = api_key
                self.strategy.api.secret_key = secret_key
                self.strategy.api.simulation_mode = False
                test_msg = "Testing real API connection..."
            else:
                # Use simulation mode if no credentials
                self.strategy.api.simulation_mode = True
                test_msg = "Testing simulation mode..."
            
            if hasattr(self, 'sentiment_text'):
                self.sentiment_text.config(state='normal')
                self.sentiment_text.insert('end', f"🔍 {test_msg}\n")
                self.sentiment_text.see('end')
                self.sentiment_text.config(state='disabled')
            
            # Test connection using synchronous wrapper
            success = self.strategy.api.sync_test_connection()
            
            if success:
                # Test balance retrieval using synchronous wrapper
                balance_result = self.strategy.api.sync_get_balance()
                
                if balance_result.get("code") == 0:
                    balance_data = balance_result.get("data", {})
                    available = balance_data.get("available", "0")
                    margin_coin = balance_data.get("marginCoin", "USDT")
                    
                    mode = "Simulation" if self.strategy.api.simulation_mode else "Live"
                    self.connection_status.config(text=f"✅ {mode} API connected", foreground='green')
                    
                    # Update capital display
                    self.capital_label.config(text=f"Capital: ${available} {margin_coin}")
                    
                    if hasattr(self, 'sentiment_text'):
                        self.sentiment_text.config(state='normal')
                        self.sentiment_text.insert('end', f"✅ Connection successful!\n")
                        self.sentiment_text.insert('end', f"💰 Balance: ${available} {margin_coin}\n")
                        self.sentiment_text.see('end')
                        self.sentiment_text.config(state='disabled')
                        
                    return True
                else:
                    error_msg = balance_result.get("msg", "Balance retrieval failed")
                    self.connection_status.config(text=f"⚠️ Limited access: {error_msg}", foreground='orange')
                    return False
            else:
                self.connection_status.config(text="❌ Connection failed", foreground='red')
                return False
                
        except Exception as e:
            self.connection_status.config(text=f"❌ Connection test failed: {e}", foreground='red')
            print(f"Connection test error: {e}")
            return False
            
            print(f"Async connection test error: {e}")

    def _toggle_auto_trading(self):
        """Toggle auto trading mode"""
        try:
            enabled = self.auto_trading_var.get()
            
            if enabled:
                # Check API connection first
                api_key = self.api_key_entry.get().strip()
                secret_key = self.secret_key_entry.get().strip()
                
                if api_key and secret_key:
                    self.strategy.api.api_key = api_key
                    self.strategy.api.secret_key = secret_key
                    self.strategy.api.set_simulation_mode(False)
                    mode_msg = "Live trading mode enabled"
                else:
                    self.strategy.api.set_simulation_mode(True)
                    mode_msg = "Simulation trading mode enabled"
                
                # Enable auto trading in strategy
                self.strategy.auto_trading_enabled = True
                
                if hasattr(self, 'sentiment_text'):
                    self.sentiment_text.config(state='normal')
                    self.sentiment_text.insert('end', f"🤖 Auto trading enabled - {mode_msg}\n")
                    self.sentiment_text.see('end')
                    self.sentiment_text.config(state='disabled')
            else:
                # Disable auto trading
                self.strategy.auto_trading_enabled = False
                
                if hasattr(self, 'sentiment_text'):
                    self.sentiment_text.config(state='normal')
                    self.sentiment_text.insert('end', f"⏸️ Auto trading disabled\n")
                    self.sentiment_text.see('end')
                    self.sentiment_text.config(state='disabled')
                    
        except Exception as e:
            print(f"Toggle auto trading error: {e}")
            
            if hasattr(self, 'sentiment_text'):
                self.sentiment_text.config(state='normal')
                self.sentiment_text.insert('end', f"❌ Auto trading toggle error: {e}\n")
                self.sentiment_text.see('end')
                self.sentiment_text.config(state='disabled')

    def _close_all_positions(self):
        """Close all open positions"""
        try:
            import asyncio
            result = asyncio.run(self._async_close_all_positions())
            return result
        except Exception as e:
            if hasattr(self, 'sentiment_text'):
                self.sentiment_text.config(state='normal')
                self.sentiment_text.insert('end', f"❌ Close positions error: {e}\n")
                self.sentiment_text.see('end')
                self.sentiment_text.config(state='disabled')
            print(f"Close positions error: {e}")

    async def _async_close_all_positions(self):
        """Async version of close all positions"""
        try:
            api_key = self.api_key_entry.get().strip()
            secret_key = self.secret_key_entry.get().strip()
            
            # Update API credentials if provided
            if api_key and secret_key:
                self.strategy.api.api_key = api_key
                self.strategy.api.secret_key = secret_key
                self.strategy.api.set_simulation_mode(False)
            else:
                self.strategy.api.set_simulation_mode(True)
            
            # Close all positions
            result = await self.strategy.api.close_all_positions()
            
            if result.get("code") == 0:
                data = result.get("data", {})
                closed_count = data.get("closed_positions", 0)
                
                message = f"✅ Closed {closed_count} positions successfully\n"
                
                if hasattr(self, 'sentiment_text'):
                    self.sentiment_text.config(state='normal')
                    self.sentiment_text.insert('end', message)
                    self.sentiment_text.see('end')
                    self.sentiment_text.config(state='disabled')
            else:
                error_msg = result.get("msg", "Unknown error")
                message = f"❌ Failed to close positions: {error_msg}\n"
                
                if hasattr(self, 'sentiment_text'):
                    self.sentiment_text.config(state='normal')
                    self.sentiment_text.insert('end', message)
                    self.sentiment_text.see('end')
                    self.sentiment_text.config(state='disabled')
                    
        except Exception as e:
            error_msg = f"❌ Close positions error: {str(e)}\n"
            
            if hasattr(self, 'sentiment_text'):
                self.sentiment_text.config(state='normal')
                self.sentiment_text.insert('end', error_msg)
                self.sentiment_text.see('end')
                self.sentiment_text.config(state='disabled')
            
            print(f"Async close positions error: {e}")
            
            # Log the test trade
            if hasattr(self, 'sentiment_text'):
                self.sentiment_text.config(state='normal')
                self.sentiment_text.insert('end', f"🧪 Test {side} order:\n")
                self.sentiment_text.insert('end', f"   Symbol: {symbol}\n")
                self.sentiment_text.insert('end', f"   Price: ${current_price:.2f}\n")
                self.sentiment_text.insert('end', f"   Size: {test_size}\n")
                self.sentiment_text.insert('end', f"   Leverage: {leverage}x\n")
                
                # Simulate trade (for safety - don't place real order yet)
                simulate = True
                if simulate:
                    self.sentiment_text.insert('end', f"✅ Test trade simulated successfully!\n")
                    self.connection_status.config(text=f"✅ Test {side} simulated at ${current_price:.2f}", foreground='green')
                else:
                    # Real trade execution (uncomment when ready)
                    # result = self.strategy.api.place_order(
                    #     symbol=symbol,
                    #     side=side,
                    #     order_type='MARKET',
                    #     quantity=test_size,
                    #     leverage=leverage
                    # )
                    pass
                    
                self.sentiment_text.see('end')
                self.sentiment_text.config(state='disabled')
            else:
                # If sentiment_text not available, just show in status
                self.connection_status.config(text=f"✅ Test {side} simulated at ${current_price:.2f}", foreground='green')
            
        except Exception as e:
            print(f"Manual trade error: {e}")
            self.connection_status.config(text=f"❌ Trade error: {str(e)}", foreground='red')

    def _toggle_api_visibility(self):
        """Toggle visibility of API key fields"""
        if self.show_api_var.get():
            self.api_key_entry.config(show='')
            self.secret_key_entry.config(show='')
        else:
            self.api_key_entry.config(show='*')
            self.secret_key_entry.config(show='*')

    def _save_api_keys(self):
        """Save API keys to .env file"""
        import os
        
        api_key = self.api_key_entry.get().strip()
        secret_key = self.secret_key_entry.get().strip()
        risk_pct = self.risk_entry.get().strip()
        
        if not api_key or not secret_key:
            self.connection_status.config(text="Error: API keys cannot be empty", foreground='red')
            return
        
        try:
            # Create or update .env file
            env_content = f"""# Bitunix API Credentials
BITUNIX_API_KEY={api_key}
BITUNIX_SECRET_KEY={secret_key}
RISK_PERCENTAGE={risk_pct if risk_pct else '0.5'}
DEFAULT_SYMBOL=BTCUSDT
"""
            
            with open('.env', 'w') as f:
                f.write(env_content)
            
            # Update environment variables
            os.environ['BITUNIX_API_KEY'] = api_key
            os.environ['BITUNIX_SECRET_KEY'] = secret_key
            os.environ['RISK_PERCENTAGE'] = risk_pct if risk_pct else '0.5'
            
            # Update strategy API client
            if hasattr(self.strategy, 'api') and hasattr(self.strategy.api, 'api_key'):
                self.strategy.api.api_key = api_key
                self.strategy.api.secret_key = secret_key
            
            self.connection_status.config(text="✓ API keys saved successfully", foreground='green')
            
        except Exception as e:
            self.connection_status.config(text=f"Error saving: {str(e)}", foreground='red')

    def _load_api_keys(self):
        """Load API keys from .env file if it exists"""
        try:
            if os.path.exists('.env'):
                from dotenv import load_dotenv
                load_dotenv()
                
                api_key = os.getenv('BITUNIX_API_KEY', '')
                secret_key = os.getenv('BITUNIX_SECRET_KEY', '')
                risk_pct = os.getenv('RISK_PERCENTAGE', '0.5')
                
                if api_key:
                    self.api_key_entry.insert(0, api_key)
                if secret_key:
                    self.secret_key_entry.insert(0, secret_key)
                if risk_pct:
                    self.risk_entry.delete(0, 'end')
                    self.risk_entry.insert(0, risk_pct)
                    
                if api_key and secret_key:
                    self.connection_status.config(text="✓ API keys loaded from .env", foreground='blue')
                    
        except Exception as e:
            print(f"Error loading API keys: {e}")
