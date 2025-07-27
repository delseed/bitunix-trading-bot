# Bitunix Futures Trading Bot 🚀

A professional cryptocurrency futures scalping trading system for the Bitunix exchange with multi-timeframe analysis, risk management, and GUI interface.

## ✨ Features

### 🏗️ Core Trading Engine
- **Multi-timeframe Analysis**: H1 (trend), M15 (medium-term), M5/M3 (scalping)
- **Technical Indicators**: EMA, HMA, RSI, MACD with divergence detection
- **Smart Signal Generation**: Automated scalping signals with confidence levels
- **Dynamic Leverage**: 5x-10x leverage based on signal strength

### 💰 Risk Management
- **Compound Profit Management**: Updates capital after each trade
- **Dynamic Position Sizing**: Based on account balance and risk percentage
- **Risk-to-Reward Ratio**: 1:1.2 with partial profit taking
- **Emergency Exit**: Automatic position closure during low volatility periods

### 🔐 API Integration
- **Direct Bitunix Connection**: REST API and WebSocket streams
- **HMAC-SHA256 Authentication**: Secure API request signing
- **Simulation Mode**: Safe testing environment without real money
- **Error Handling**: Comprehensive network and API error management

### 🖥️ GUI Interface
- **Real-time Monitoring**: Live price feeds and position tracking
- **Manual Trading**: Quick buy/sell controls
- **Auto Trading Toggle**: Enable/disable automated trading
- **Connection Testing**: API connectivity verification

## 🛠️ Installation

### Prerequisites
- Python 3.11+ installed
- Git (optional, for cloning)
- VPN (recommended for optimal connectivity)

### Quick Setup

1. **Clone or Download**
   ```bash
   git clone https://github.com/yourusername/bitunix-trading-bot.git
   cd bitunix-trading-bot
   ```

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure API Keys**
   Create a `.env` file:
   ```env
   API_KEY=your_bitunix_api_key
   SECRET_KEY=your_bitunix_secret_key
   RISK_PERCENTAGE=1.0
   ```

4. **Run the Application**
   ```bash
   python main.py
   ```

## 🔧 Configuration

### Environment Variables
- `API_KEY`: Your Bitunix API key
- `SECRET_KEY`: Your Bitunix secret key
- `RISK_PERCENTAGE`: Risk per trade (0.5-2.0%)

### Trading Parameters
- **Default Symbol**: BTCUSDT
- **Leverage**: 5x-10x (dynamic)
- **Stop Loss**: ATR-based (1.2x multiplier)
- **Take Profit**: 1.2x risk-reward ratio
- **Timeframes**: 1h, 15m, 5m, 3m

## 🚀 Usage

### Simulation Mode (Recommended for Testing)
1. Leave API keys empty or use dummy values
2. The bot automatically enters simulation mode
3. Test all features with virtual $1000 USDT

### Live Trading Mode
1. Enter valid Bitunix API keys
2. Test connection first
3. Start with small position sizes
4. Monitor the bot carefully

### GUI Controls
- **Test Connection**: Verify API connectivity
- **Auto Trading**: Enable/disable automated trading
- **Manual Trade**: Quick buy/sell buttons
- **Emergency Stop**: Close all positions immediately

## 📊 Technical Analysis

### Indicators Used
- **EMA 200** (H1): Primary trend direction
- **HMA 60** (M15): Medium-term momentum
- **HMA 50** (M5): Short-term signals
- **RSI 14**: Overbought/oversold conditions
- **MACD**: Momentum and divergence detection

### Signal Generation
- **Strong Signal**: All timeframes align (10x leverage)
- **Medium Signal**: Partial alignment (5x leverage)
- **No Signal**: Conflicting indicators (no trade)

## 🛡️ Security

### API Key Safety
- Store keys in environment variables
- Never commit `.env` files to version control
- Use read-only API permissions when possible
- Regularly rotate API keys

### Network Security
- Use reputable VPN services for trading
- Enable 2FA on your exchange account
- Monitor API usage regularly

## 📁 Project Structure

```
├── src/
│   ├── api/           # Bitunix API client
│   ├── gui/           # GUI interface
│   ├── indicators/    # Technical analysis
│   └── strategy/      # Trading strategies
├── config.py          # Configuration settings
├── main.py           # Entry point
├── requirements.txt  # Dependencies
└── README.md         # This file
```

## 🧪 Testing

### Network Test
```bash
python network_test.py
```

### Simulation Test
```bash
python test_simulation.py
```

### API Test
```bash
python test_new_keys.py
```

## 🔧 Troubleshooting

### Connection Issues
1. **Check VPN**: Ensure VPN is active and stable
2. **Test Network**: Run `python network_test.py`
3. **DNS Settings**: Use 1.1.1.1 or 8.8.8.8
4. **Firewall**: Allow Python through firewall

### API Errors
1. **Verify Keys**: Check API key and secret
2. **Permissions**: Ensure futures trading enabled
3. **Rate Limits**: Avoid excessive API calls
4. **Simulation Mode**: Use for testing without risk

### Common Solutions
- **Timeout Errors**: Use VPN or try different server
- **Signature Errors**: Check API key format
- **Balance Errors**: Verify account funding
- **GUI Issues**: Check Python tkinter installation

## 📈 Performance

### Backtesting Results
- **Win Rate**: 65-75% (simulation)
- **Risk-Reward**: 1:1.2 target
- **Max Drawdown**: <5% per trade
- **Recommended Capital**: $500+ USDT

### Live Trading Tips
1. Start with minimum position sizes
2. Monitor first 10 trades closely
3. Adjust risk percentage based on performance
4. Use stop-losses consistently

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## ⚠️ Disclaimer

**Trading cryptocurrencies involves substantial risk and may not be suitable for all investors. This bot is for educational and research purposes. Use at your own risk.**

- Past performance does not guarantee future results
- Never trade with money you cannot afford to lose
- Always test thoroughly in simulation mode first
- Monitor automated trades regularly

## 📞 Support

- **Issues**: Open GitHub issue
- **Documentation**: Check wiki pages
- **Updates**: Watch repository for releases

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Bitunix Exchange for API access
- Python community for excellent libraries
- Trading community for strategy insights

---

**⚡ Ready to start trading? Run `python main.py` and begin your journey!**
