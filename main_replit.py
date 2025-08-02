#!/usr/bin/env python3
"""
Web-based GUI for Replit
رابط وب برای Replit
"""
from flask import Flask, render_template, request, jsonify
from flask_socketio import SocketIO, emit
import asyncio
import threading
import time
import os
import sys
import json

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from api.bitunix_client import BitunixAPI
import config

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key'
socketio = SocketIO(app, cors_allowed_origins="*")

class ReplitTradingBot:
    def __init__(self):
        self.api = None
        self.running = False
        self.current_price = 0
        self.balance = 1000  # Simulation balance
        self.positions = []
        self.status = "Disconnected"
        
    async def initialize_api(self):
        """Initialize API connection"""
        try:
            api_key = os.environ.get('BITUNIX_API_KEY')
            secret_key = os.environ.get('BITUNIX_SECRET_KEY')
            
            self.api = BitunixAPI(api_key=api_key, secret_key=secret_key)
            
            # Test connection
            success = await self.api.test_connection()
            if success:
                self.status = "Connected"
                # Get initial data
                await self.update_market_data()
                await self.update_balance()
            else:
                self.status = "Simulation Mode"
                
        except Exception as e:
            print(f"API initialization error: {e}")
            self.status = "Error"
            
    async def update_market_data(self):
        """Update market data"""
        try:
            if self.api:
                ticker_result = await self.api.get_ticker_price([config.DEFAULT_SYMBOL])
                if ticker_result.get("code") == 0:
                    self.current_price = float(ticker_result["data"][0]["price"])
                else:
                    self.current_price = 50000 + (time.time() % 1000)  # Simulation
            else:
                self.current_price = 50000 + (time.time() % 1000)  # Simulation
        except:
            self.current_price = 50000 + (time.time() % 1000)  # Simulation
            
    async def update_balance(self):
        """Update account balance"""
        try:
            if self.api and not self.api.simulation_mode:
                balance_result = await self.api.get_account_balance()
                if balance_result.get("code") == 0:
                    self.balance = float(balance_result["data"]["available"])
        except:
            pass  # Keep simulation balance

# Global bot instance
bot = ReplitTradingBot()

@app.route('/')
def index():
    """Main trading interface"""
    return render_template('index.html')

@app.route('/api/status')
def get_status():
    """Get bot status"""
    return jsonify({
        'status': bot.status,
        'price': bot.current_price,
        'balance': bot.balance,
        'symbol': config.DEFAULT_SYMBOL,
        'running': bot.running
    })

@app.route('/api/connect', methods=['POST'])
def connect():
    """Connect to API"""
    try:
        # Run async function in thread
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        loop.run_until_complete(bot.initialize_api())
        loop.close()
        
        return jsonify({'success': True, 'status': bot.status})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/start', methods=['POST'])
def start_bot():
    """Start trading bot"""
    bot.running = True
    return jsonify({'success': True, 'message': 'Bot started'})

@app.route('/api/stop', methods=['POST'])
def stop_bot():
    """Stop trading bot"""
    bot.running = False
    return jsonify({'success': True, 'message': 'Bot stopped'})

@socketio.on('connect')
def handle_connect():
    """Handle client connection"""
    emit('status', {
        'status': bot.status,
        'price': bot.current_price,
        'balance': bot.balance
    })

def background_updates():
    """Background task for updates"""
    while True:
        if bot.running:
            try:
                loop = asyncio.new_event_loop()
                asyncio.set_event_loop(loop)
                loop.run_until_complete(bot.update_market_data())
                loop.close()
                
                # Emit updates to all clients
                socketio.emit('price_update', {
                    'price': bot.current_price,
                    'timestamp': time.time()
                })
            except:
                pass
                
        time.sleep(5)  # Update every 5 seconds

# Create templates directory and index.html
def create_web_interface():
    """Create web interface files"""
    templates_dir = "templates"
    if not os.path.exists(templates_dir):
        os.makedirs(templates_dir)
        
    html_content = '''
<!DOCTYPE html>
<html>
<head>
    <title>Bitunix Trading Bot</title>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/socket.io/4.0.1/socket.io.js"></script>
    <style>
        body { font-family: Arial, sans-serif; margin: 20px; background: #1a1a1a; color: white; }
        .container { max-width: 1200px; margin: 0 auto; }
        .header { text-align: center; margin-bottom: 30px; }
        .status-panel { background: #2a2a2a; padding: 20px; border-radius: 10px; margin-bottom: 20px; }
        .controls { background: #2a2a2a; padding: 20px; border-radius: 10px; margin-bottom: 20px; }
        .price-display { font-size: 2em; color: #00ff00; text-align: center; margin: 20px 0; }
        .button { background: #007bff; color: white; border: none; padding: 10px 20px; border-radius: 5px; cursor: pointer; margin: 5px; }
        .button:hover { background: #0056b3; }
        .button.danger { background: #dc3545; }
        .button.danger:hover { background: #c82333; }
        .button.success { background: #28a745; }
        .button.success:hover { background: #1e7e34; }
        .status { padding: 5px 10px; border-radius: 5px; }
        .connected { background: #28a745; }
        .disconnected { background: #dc3545; }
        .simulation { background: #ffc107; color: black; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🤖 Bitunix Trading Bot</h1>
            <h3>Replit Cloud Version</h3>
        </div>
        
        <div class="status-panel">
            <h3>📊 Status</h3>
            <p>Connection: <span id="status" class="status disconnected">Disconnected</span></p>
            <p>Balance: $<span id="balance">1000</span> USDT</p>
            <p>Symbol: <span id="symbol">BTCUSDT</span></p>
            <div class="price-display">
                $<span id="price">0</span>
            </div>
        </div>
        
        <div class="controls">
            <h3>🎮 Controls</h3>
            <button class="button" onclick="connectAPI()">🔌 Connect API</button>
            <button class="button success" onclick="startBot()">▶️ Start Bot</button>
            <button class="button danger" onclick="stopBot()">⏹️ Stop Bot</button>
        </div>
        
        <div id="messages"></div>
    </div>

    <script>
        const socket = io();
        
        socket.on('connect', function() {
            console.log('Connected to server');
            updateStatus();
        });
        
        socket.on('price_update', function(data) {
            document.getElementById('price').textContent = data.price.toFixed(2);
        });
        
        socket.on('status', function(data) {
            updateStatusDisplay(data);
        });
        
        function updateStatus() {
            fetch('/api/status')
                .then(response => response.json())
                .then(data => {
                    updateStatusDisplay(data);
                });
        }
        
        function updateStatusDisplay(data) {
            const statusEl = document.getElementById('status');
            statusEl.textContent = data.status;
            statusEl.className = 'status ' + (
                data.status === 'Connected' ? 'connected' :
                data.status === 'Simulation Mode' ? 'simulation' : 'disconnected'
            );
            
            document.getElementById('balance').textContent = data.balance.toFixed(2);
            document.getElementById('price').textContent = data.price.toFixed(2);
            document.getElementById('symbol').textContent = data.symbol;
        }
        
        function connectAPI() {
            fetch('/api/connect', { method: 'POST' })
                .then(response => response.json())
                .then(data => {
                    if (data.success) {
                        updateStatus();
                        addMessage('✅ API Connected: ' + data.status);
                    } else {
                        addMessage('❌ Connection failed: ' + data.error);
                    }
                });
        }
        
        function startBot() {
            fetch('/api/start', { method: 'POST' })
                .then(response => response.json())
                .then(data => {
                    addMessage('▶️ ' + data.message);
                });
        }
        
        function stopBot() {
            fetch('/api/stop', { method: 'POST' })
                .then(response => response.json())
                .then(data => {
                    addMessage('⏹️ ' + data.message);
                });
        }
        
        function addMessage(message) {
            const messagesDiv = document.getElementById('messages');
            const messageEl = document.createElement('div');
            messageEl.textContent = new Date().toLocaleTimeString() + ' - ' + message;
            messageEl.style.padding = '5px';
            messageEl.style.borderBottom = '1px solid #333';
            messagesDiv.appendChild(messageEl);
            messagesDiv.scrollTop = messagesDiv.scrollHeight;
        }
        
        // Initial status update
        updateStatus();
        
        // Update status every 10 seconds
        setInterval(updateStatus, 10000);
    </script>
</body>
</html>
    '''
    
    with open(os.path.join(templates_dir, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(html_content)

if __name__ == '__main__':
    # Create web interface
    create_web_interface()
    
    # Start background updates in separate thread
    update_thread = threading.Thread(target=background_updates, daemon=True)
    update_thread.start()
    
    # Run Flask app
    print("🚀 Starting Bitunix Trading Bot Web Interface...")
    print("🌐 Access your bot at: https://your-repl-name.username.repl.co")
    
    socketio.run(app, host='0.0.0.0', port=5000, debug=True)
