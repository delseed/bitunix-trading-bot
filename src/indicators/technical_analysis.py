import pandas as pd
import numpy as np
from typing import List, Tuple, Optional
from dataclasses import dataclass

@dataclass
class IndicatorResult:
    """Result of indicator calculation"""
    values: List[float]
    signals: List[str]  # 'BUY', 'SELL', or 'NEUTRAL'
    timestamp: List[int]

class TechnicalIndicators:
    """
    Technical Analysis Indicators for Cryptocurrency Trading
    """
    
    @staticmethod
    def ema(data: List[float], period: int) -> List[float]:
        """Exponential Moving Average"""
        if len(data) < period:
            return [0.0] * len(data)
        
        df = pd.DataFrame({'price': data})
        ema_values = df['price'].ewm(span=period, adjust=False).mean()
        return ema_values.tolist()
    
    @staticmethod
    def hma(data: List[float], period: int) -> List[float]:
        """Hull Moving Average"""
        if len(data) < period:
            return [0.0] * len(data)
        
        half_period = period // 2
        sqrt_period = int(np.sqrt(period))
        
        # Calculate WMA for half period
        wma_half = TechnicalIndicators.wma(data, half_period)
        # Multiply by 2
        wma_half_doubled = [x * 2 for x in wma_half]
        
        # Calculate WMA for full period
        wma_full = TechnicalIndicators.wma(data, period)
        
        # Subtract: 2*WMA(half) - WMA(full)
        raw_hma = []
        for i in range(len(data)):
            if i < period - 1:
                raw_hma.append(0.0)
            else:
                raw_hma.append(wma_half_doubled[i] - wma_full[i])
        
        # Apply WMA with sqrt(period) to the result
        return TechnicalIndicators.wma(raw_hma, sqrt_period)
    
    @staticmethod
    def wma(data: List[float], period: int) -> List[float]:
        """Weighted Moving Average"""
        if len(data) < period:
            return [0.0] * len(data)
        
        result = []
        for i in range(len(data)):
            if i < period - 1:
                result.append(0.0)
            else:
                weights = list(range(1, period + 1))
                weighted_sum = sum(data[i-period+1+j] * weights[j] for j in range(period))
                weight_sum = sum(weights)
                result.append(weighted_sum / weight_sum)
        
        return result
    
    @staticmethod
    def rsi(data: List[float], period: int = 14) -> List[float]:
        """Relative Strength Index"""
        if len(data) < period + 1:
            return [50.0] * len(data)
        
        # Manual RSI calculation
        gains = []
        losses = []
        
        for i in range(1, len(data)):
            change = data[i] - data[i-1]
            if change > 0:
                gains.append(change)
                losses.append(0)
            else:
                gains.append(0)
                losses.append(abs(change))
        
        # Prepend zero for first value
        gains.insert(0, 0)
        losses.insert(0, 0)
        
        rsi_values = []
        for i in range(len(data)):
            if i < period:
                # Use simple average for initial values
                avg_gain = sum(gains[:i+1]) / (i+1) if i > 0 else 0
                avg_loss = sum(losses[:i+1]) / (i+1) if i > 0 else 0.0001
            else:
                # Use SMA for the period
                avg_gain = sum(gains[i-period+1:i+1]) / period
                avg_loss = sum(losses[i-period+1:i+1]) / period
                if avg_loss == 0:
                    avg_loss = 0.0001
            
            rs = avg_gain / avg_loss
            rsi = 100 - (100 / (1 + rs))
            rsi_values.append(rsi)
        
        return rsi_values
    
    @staticmethod
    def macd(data: List[float], fast: int = 12, slow: int = 26, signal: int = 9) -> Tuple[List[float], List[float], List[float]]:
        """MACD (Moving Average Convergence Divergence)"""
        if len(data) < slow:
            zeros = [0.0] * len(data)
            return zeros, zeros, zeros
        
        # Calculate EMAs
        ema_fast = TechnicalIndicators.ema(data, fast)
        ema_slow = TechnicalIndicators.ema(data, slow)
        
        # MACD line
        macd_line = [fast_val - slow_val for fast_val, slow_val in zip(ema_fast, ema_slow)]
        
        # Signal line (EMA of MACD)
        signal_line = TechnicalIndicators.ema(macd_line, signal)
        
        # Histogram
        histogram = [macd_val - signal_val for macd_val, signal_val in zip(macd_line, signal_line)]
        
        return macd_line, signal_line, histogram
    
    @staticmethod
    def atr(high: List[float], low: List[float], close: List[float], period: int = 14) -> List[float]:
        """Average True Range"""
        if len(high) < 2:
            return [0.0] * len(high)
        
        true_ranges = []
        for i in range(len(high)):
            if i == 0:
                true_ranges.append(high[i] - low[i])
            else:
                tr1 = high[i] - low[i]
                tr2 = abs(high[i] - close[i-1])
                tr3 = abs(low[i] - close[i-1])
                true_ranges.append(max(tr1, tr2, tr3))
        
        # Calculate ATR using SMA
        atr_values = []
        for i in range(len(true_ranges)):
            if i < period - 1:
                atr_values.append(sum(true_ranges[:i+1]) / (i+1))
            else:
                atr_values.append(sum(true_ranges[i-period+1:i+1]) / period)
        
        return atr_values
    
    @staticmethod
    def detect_divergence(price_data: List[float], indicator_data: List[float], lookback: int = 5) -> str:
        """
        Detect bullish/bearish divergence between price and indicator
        Returns: 'BULLISH', 'BEARISH', or 'NONE'
        """
        if len(price_data) < lookback * 2 or len(indicator_data) < lookback * 2:
            return 'NONE'
        
        # Get recent peaks and troughs
        price_recent = price_data[-lookback:]
        indicator_recent = indicator_data[-lookback:]
        
        price_prev = price_data[-lookback*2:-lookback]
        indicator_prev = indicator_data[-lookback*2:-lookback]
        
        # Find local maxima and minima
        price_recent_max = max(price_recent)
        price_recent_min = min(price_recent)
        price_prev_max = max(price_prev)
        price_prev_min = min(price_prev)
        
        indicator_recent_max = max(indicator_recent)
        indicator_recent_min = min(indicator_recent)
        indicator_prev_max = max(indicator_prev)
        indicator_prev_min = min(indicator_prev)
        
        # Bullish divergence: price makes lower low, indicator makes higher low
        if (price_recent_min < price_prev_min and 
            indicator_recent_min > indicator_prev_min):
            return 'BULLISH'
        
        # Bearish divergence: price makes higher high, indicator makes lower high
        if (price_recent_max > price_prev_max and 
            indicator_recent_max < indicator_prev_max):
            return 'BEARISH'
        
        return 'NONE'
    
    @staticmethod
    def calculate_slope(data: List[float], period: int = 3) -> float:
        """Calculate slope of the last 'period' data points"""
        if len(data) < period:
            return 0.0
        
        recent_data = data[-period:]
        x = list(range(len(recent_data)))
        
        # Linear regression slope calculation
        n = len(recent_data)
        sum_x = sum(x)
        sum_y = sum(recent_data)
        sum_xy = sum(x[i] * recent_data[i] for i in range(n))
        sum_x2 = sum(xi * xi for xi in x)
        
        if n * sum_x2 - sum_x * sum_x == 0:
            return 0.0
        
        slope = (n * sum_xy - sum_x * sum_y) / (n * sum_x2 - sum_x * sum_x)
        return slope
    
    @staticmethod
    def get_candle_pattern(open_price: float, high: float, low: float, close: float) -> str:
        """
        Identify basic candlestick patterns
        Returns pattern name or 'NONE'
        """
        body = abs(close - open_price)
        upper_shadow = high - max(close, open_price)
        lower_shadow = min(close, open_price) - low
        total_range = high - low
        
        if total_range == 0:
            return 'NONE'
        
        body_ratio = body / total_range
        upper_ratio = upper_shadow / total_range
        lower_ratio = lower_shadow / total_range
        
        # Doji patterns
        if body_ratio < 0.1:
            if upper_ratio > 0.4 and lower_ratio < 0.1:
                return 'DRAGONFLY_DOJI'
            elif lower_ratio > 0.4 and upper_ratio < 0.1:
                return 'GRAVESTONE_DOJI'
            else:
                return 'DOJI'
        
        # Hammer patterns
        if close > open_price and lower_ratio > 0.6 and upper_ratio < 0.1:
            return 'HAMMER'
        
        if close < open_price and lower_ratio > 0.6 and upper_ratio < 0.1:
            return 'HANGING_MAN'
        
        # Shooting star
        if close < open_price and upper_ratio > 0.6 and lower_ratio < 0.1:
            return 'SHOOTING_STAR'
        
        # Strong bullish/bearish
        if body_ratio > 0.7:
            if close > open_price:
                return 'STRONG_BULL'
            else:
                return 'STRONG_BEAR'
        
        return 'NONE'
