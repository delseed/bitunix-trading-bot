# Installation Guide for CryptoScalper AI (Windows)

## Quick Start

### Option 1: Pre-built Executable (Recommended)
1. Download `CryptoScalper-AI.exe` 
2. Create `.env` file in same folder:
   ```
   BITUNIX_API_KEY=your_api_key
   BITUNIX_SECRET_KEY=your_secret_key
   RISK_PERCENTAGE=0.5
   ```
3. Double-click `CryptoScalper-AI.exe` to run

### Option 2: Build from Source
1. Install Python 3.13+
2. Download/clone project folder
3. Run `build.bat` in PowerShell
4. Find executable in `dist\` folder

## Features
- ✅ Multi-timeframe scalping strategy
- ✅ Bitunix futures API integration  
- ✅ Real-time WebSocket data
- ✅ Compound profit management
- ✅ Emergency exit conditions
- ✅ Professional GUI interface
- ✅ Detailed trade logging

## System Requirements
- Windows 10/11 (64-bit)
- 4GB RAM minimum
- Stable internet connection
- Bitunix futures account with API access

## Troubleshooting
- **"Python not found"**: Install Python from python.org
- **"API Error"**: Check your .env file credentials
- **"WebSocket failed"**: Check internet connection
- **High CPU usage**: Normal during active trading

## Safety Notes
⚠️ **Never share your API keys**
⚠️ **Start with small risk percentage (0.5%)**
⚠️ **Monitor first trades manually**
⚠️ **Keep stop-loss enabled always**

## Support
- Check logs in GUI for detailed error messages
- Ensure Bitunix API permissions include futures trading
- Test with demo account first if available
