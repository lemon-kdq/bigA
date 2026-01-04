"""
技术指标计算模块
"""
import pandas as pd
import numpy as np
from typing import Dict, Optional

class TechnicalIndicators:
    """技术指标计算类"""
    
    @staticmethod
    def calculate_ma(df: pd.DataFrame, periods: list = [5, 10, 20]) -> pd.DataFrame:
        """
        计算移动平均线 (Moving Average)
        
        Args:
            df: 包含close列的DataFrame
            periods: 均线周期列表
        
        Returns:
            添加了MA列的DataFrame
        """
        for period in periods:
            df[f'ma{period}'] = df['close'].rolling(window=period).mean()
        return df
    
    @staticmethod
    def calculate_rsi(df: pd.DataFrame, period: int = 14) -> pd.DataFrame:
        """
        计算相对强弱指数 (Relative Strength Index)
        
        Args:
            df: 包含close列的DataFrame
            period: RSI周期，通常为14
        
        Returns:
            添加了RSI列的DataFrame
        """
        delta = df['close'].diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
        
        rs = gain / loss
        df['rsi'] = 100 - (100 / (1 + rs))
        
        return df
    
    @staticmethod
    def calculate_macd(df: pd.DataFrame, fast: int = 12, slow: int = 26, signal: int = 9) -> pd.DataFrame:
        """
        计算MACD指标 (Moving Average Convergence Divergence)
        
        Args:
            df: 包含close列的DataFrame
            fast: 快线周期
            slow: 慢线周期
            signal: 信号线周期
        
        Returns:
            添加了MACD相关列的DataFrame
        """
        exp1 = df['close'].ewm(span=fast, adjust=False).mean()
        exp2 = df['close'].ewm(span=slow, adjust=False).mean()
        
        df['macd'] = exp1 - exp2
        df['macd_signal'] = df['macd'].ewm(span=signal, adjust=False).mean()
        df['macd_diff'] = df['macd'] - df['macd_signal']
        
        return df
    
    @staticmethod
    def calculate_kdj(df: pd.DataFrame, period: int = 9, k_period: int = 3, d_period: int = 3) -> pd.DataFrame:
        """
        计算KDJ指标 (Stochastic Oscillator)
        
        Args:
            df: 包含high, low, close列的DataFrame
            period: KDJ周期
            k_period: K线平滑周期
            d_period: D线平滑周期
        
        Returns:
            添加了KDJ列的DataFrame
        """
        low_min = df['low'].rolling(window=period).min()
        high_max = df['high'].rolling(window=period).max()
        
        rsv = (df['close'] - low_min) / (high_max - low_min) * 100
        
        # 初始化K, D, J
        df['kdj_k'] = rsv.ewm(span=k_period, adjust=False).mean()
        df['kdj_d'] = df['kdj_k'].ewm(span=d_period, adjust=False).mean()
        df['kdj_j'] = 3 * df['kdj_k'] - 2 * df['kdj_d']
        
        return df
    
    @staticmethod
    def calculate_bollinger_bands(df: pd.DataFrame, period: int = 20, std_dev: int = 2) -> pd.DataFrame:
        """
        计算布林带 (Bollinger Bands)
        
        Args:
            df: 包含close列的DataFrame
            period: 布林带周期
            std_dev: 标准差倍数
        
        Returns:
            添加了布林带列的DataFrame
        """
        sma = df['close'].rolling(window=period).mean()
        std = df['close'].rolling(window=period).std()
        
        df['bb_mid'] = sma
        df['bb_upper'] = sma + (std * std_dev)
        df['bb_lower'] = sma - (std * std_dev)
        
        return df
    
    @staticmethod
    def calculate_volume_indicators(df: pd.DataFrame, periods: list = [5, 20]) -> pd.DataFrame:
        """
        计算成交量指标
        
        Args:
            df: 包含volume列的DataFrame
            periods: 成交量均线周期列表
        
        Returns:
            添加了成交量指标列的DataFrame
        """
        for period in periods:
            df[f'volume_ma{period}'] = df['volume'].rolling(window=period).mean()
        
        return df
    
    @staticmethod
    def calculate_all_indicators(df: pd.DataFrame) -> pd.DataFrame:
        """
        计算所有技术指标
        
        Args:
            df: 包含OHLCV数据的DataFrame
        
        Returns:
            包含所有技术指标的DataFrame
        """
        df = df.copy()
        
        # 确保数据按时间排序
        df = df.sort_values('trade_date').reset_index(drop=True)
        
        # 计算各种指标
        df = TechnicalIndicators.calculate_ma(df)
        df = TechnicalIndicators.calculate_rsi(df)
        df = TechnicalIndicators.calculate_macd(df)
        df = TechnicalIndicators.calculate_kdj(df)
        df = TechnicalIndicators.calculate_bollinger_bands(df)
        df = TechnicalIndicators.calculate_volume_indicators(df)
        
        return df

    @staticmethod
    def get_latest_indicators(df: pd.DataFrame) -> Dict[str, float]:
        """
        获取最新的技术指标值
        
        Args:
            df: 包含技术指标的DataFrame
        
        Returns:
            最新指标字典
        """
        if df.empty:
            return {}
        
        latest = df.iloc[-1]
        
        return {
            'close': float(latest['close']),
            'ma5': float(latest.get('ma5', np.nan)),
            'ma10': float(latest.get('ma10', np.nan)),
            'ma20': float(latest.get('ma20', np.nan)),
            'rsi': float(latest.get('rsi', np.nan)),
            'macd': float(latest.get('macd', np.nan)),
            'macd_signal': float(latest.get('macd_signal', np.nan)),
            'kdj_k': float(latest.get('kdj_k', np.nan)),
            'kdj_d': float(latest.get('kdj_d', np.nan)),
            'kdj_j': float(latest.get('kdj_j', np.nan)),
            'bb_upper': float(latest.get('bb_upper', np.nan)),
            'bb_mid': float(latest.get('bb_mid', np.nan)),
            'bb_lower': float(latest.get('bb_lower', np.nan)),
            'volume_ma5': float(latest.get('volume_ma5', np.nan)),
            'volume_ma20': float(latest.get('volume_ma20', np.nan)),
        }
