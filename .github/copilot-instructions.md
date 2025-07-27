<!-- Use this file to provide workspace-specific custom instructions to Copilot. For more details, visit https://code.visualstudio.com/docs/copilot/copilot-customization#_use-a-githubcopilotinstructionsmd-file -->

# Bitunix Futures Trading Bot Instructions

This project implements an advanced cryptocurrency futures scalping trading system for the Bitunix exchange with the following key features:

## Project Structure
- **Core Trading Engine**: Multi-timeframe analysis with EMA, HMA, RSI, MACD indicators
- **API Integration**: Direct connection to Bitunix REST API and WebSocket streams
- **Risk Management**: Compound profit calculation and dynamic position sizing
- **GUI Interface**: Real-time monitoring and control panel
- **Signal Generation**: Automated scalping signals with 5-10x leverage

## Key Components to Remember
- All API requests must use HMAC-SHA256 signatures
- Compound profit management updates capital after each trade
- Multi-timeframe filters: H1 (trend), M15 (medium-term), M5/M3 (short-term)
- Dynamic leverage based on signal strength (5x or 10x)
- Risk-to-reward ratio of 1:1.2 with partial profit taking

## Coding Guidelines
- Use async/await for API calls and WebSocket connections
- Implement proper error handling for network issues
- Store sensitive API keys in environment variables
- Use pandas for efficient technical indicator calculations
- Implement thread-safe operations for GUI updates
