# Configuration file for Bitunix Trading Bot

# API Configuration
BITUNIX_BASE_URL = "https://fapi.bitunix.com"
BITUNIX_WS_URL = "wss://stream.bitunix.com/futures"

# Trading Configuration
DEFAULT_SYMBOL = "BTCUSDT"
DEFAULT_LEVERAGE_HIGH = 10  # When all filters confirm
DEFAULT_LEVERAGE_LOW = 5   # When some filters confirm

# Risk Management
DEFAULT_RISK_PERCENTAGE = 0.5  # 0.5% of capital per trade
MAX_RISK_PERCENTAGE = 1.0     # Maximum 1% risk
MIN_BALANCE_REQUIRED = 50.0   # Minimum balance in USDT

# Technical Indicators Parameters
EMA_PERIOD_H1 = 200     # H1 trend filter
HMA_PERIOD_M15 = 60     # M15 medium-term filter
HMA_PERIOD_M5 = 50      # M5 short-term filter
HMA_PERIOD_M3 = 60      # M3 short-term filter
RSI_PERIOD = 14         # RSI period
MACD_FAST = 12          # MACD fast EMA
MACD_SLOW = 26          # MACD slow EMA
MACD_SIGNAL = 9         # MACD signal line
ATR_PERIOD = 14         # ATR period

# Risk-Reward Settings
STOP_LOSS_ATR_MULTIPLIER = 1.2   # Stop loss = ATR * 1.2
RISK_REWARD_RATIO = 1.2          # Target = Stop Loss * 1.2

# Profit Taking Settings
PARTIAL_PROFIT_1 = 0.4   # 40% at 1x R
PARTIAL_PROFIT_2 = 0.3   # 30% at 1.2x R
TRAILING_PROFIT = 0.3    # 30% with trailing stop

# Timeframes for analysis
TIMEFRAMES = {
    'H1': '1h',
    'M15': '15m',
    'M5': '5m',
    'M3': '3m'
}

# WebSocket streams
WS_STREAMS = ['1h', '15m', '5m', '3m']

# Divergence detection settings
DIVERGENCE_LOOKBACK = 5

# Emergency exit settings
EMERGENCY_EXIT_HOURS = [22, 23]  # Hours before low volatility period

# Logging configuration
LOG_LEVEL = "INFO"
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"

# GUI Configuration
GUI_UPDATE_INTERVAL = 1000  # milliseconds
BUFFER_MAX_LEN = 500  # max stored klines per timeframe
GUI_WINDOW_TITLE = "Bitunix Scalping Bot"
GUI_WINDOW_SIZE = "1000x700"
