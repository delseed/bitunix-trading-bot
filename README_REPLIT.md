# Bitunix Trading Bot - Replit Version

A professional cryptocurrency futures trading bot for Bitunix exchange, optimized for Replit deployment.

## 🚀 Quick Start on Replit

### 1. Create New Replit
1. Go to [replit.com](https://replit.com)
2. Click "Create Repl"
3. Select "Python" template
4. Name it: `bitunix-trading-bot`

### 2. Upload Files
Upload all files from this project to your Replit workspace.

### 3. Install Dependencies
Run in Replit shell:
```bash
pip install -r requirements.txt
```

### 4. Set Environment Variables
In Replit Secrets (🔒 icon):
- `BITUNIX_API_KEY`: Your Bitunix API key
- `BITUNIX_SECRET_KEY`: Your Bitunix secret key

### 5. Run the Bot
```bash
python main.py
```

## 📁 Project Structure
```
├── main.py                 # Entry point
├── config.py              # Configuration
├── requirements.txt       # Dependencies
├── replit_setup.py       # Replit-specific setup
├── src/
│   ├── api/
│   │   └── bitunix_client.py
│   ├── gui/
│   │   └── main_window.py
│   ├── indicators/
│   │   └── technical_analysis.py
│   └── strategy/
│       └── trading_strategy.py
└── docs/
    └── replit_guide.md
```

## ⚙️ Features
- 📊 Multi-timeframe analysis (H1, M15, M5, M3)
- 🎯 Advanced technical indicators (EMA, HMA, RSI, MACD)
- ⚖️ Risk management & position sizing
- 💰 Compound profit management
- 🖥️ Web-based GUI interface
- 🔒 Simulation mode for safe testing
- 🛡️ Emergency stop functionality

## 🌐 Replit Advantages
- ✅ Always-on cloud hosting
- ✅ Built-in code editor
- ✅ Automatic environment setup
- ✅ Easy sharing and collaboration
- ✅ No local installation required

## 🔧 Configuration
Edit `config.py` to customize:
- Trading pairs
- Risk settings
- Indicator parameters
- Leverage settings

## 🚀 Usage
1. **Simulation Mode**: Test without real money
2. **Manual Trading**: Place trades manually
3. **Auto Trading**: Let the bot trade automatically
4. **Monitoring**: Real-time market analysis

## 📞 Support
For questions or issues:
1. Check the documentation
2. Review error logs
3. Test in simulation mode first

## ⚠️ Disclaimer
Trading cryptocurrencies involves risk. Use simulation mode first and never invest more than you can afford to lose.

---
**Happy Trading! 🎉**
