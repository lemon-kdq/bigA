"""
趋势预测模块
"""
import pandas as pd
import numpy as np
from typing import Tuple, Dict
from datetime import timedelta

class TrendPredictor:
    """趋势预测类"""
    
    @staticmethod
    def simple_ma_prediction(df: pd.DataFrame, days: int = 1) -> Tuple[float, str, float]:
        """
        简单移动平均预测 - 基于5日均线方向
        
        Args:
            df: 包含技术指标的DataFrame
            days: 预测天数（默认1天）
        
        Returns:
            (预测涨跌幅, 预测方向, 置信度)
        """
        if df.empty or len(df) < 5:
            return 0, "未知", 0.3
        
        latest = df.iloc[-1]
        close = latest['close']
        ma5 = latest.get('ma5', np.nan)
        ma20 = latest.get('ma20', np.nan)
        
        if pd.isna(ma5) or pd.isna(ma20):
            return 0, "未知", 0.3
        
        # 基于均线位置预测
        if close > ma5 > ma20:
            # 强上升趋势
            change_pct = 1.5
            direction = "上升"
            confidence = 0.65
        elif close > ma20 and ma5 > ma20:
            # 温和上升趋势
            change_pct = 0.8
            direction = "上升"
            confidence = 0.60
        elif close < ma5 < ma20:
            # 强下降趋势
            change_pct = -1.5
            direction = "下降"
            confidence = 0.65
        elif close < ma20 and ma5 < ma20:
            # 温和下降趋势
            change_pct = -0.8
            direction = "下降"
            confidence = 0.60
        else:
            # 盘整
            change_pct = 0
            direction = "盘整"
            confidence = 0.50
        
        return change_pct, direction, confidence
    
    @staticmethod
    def linear_regression_prediction(df: pd.DataFrame, 
                                     window: int = 20, 
                                     forecast_days: int = 5) -> Tuple[float, str, float]:
        """
        线性回归预测 - 基于历史数据拟合
        
        Args:
            df: 包含close列的DataFrame
            window: 用于拟合的历史数据窗口
            forecast_days: 预测天数
        
        Returns:
            (预测涨跌幅, 预测方向, 置信度)
        """
        if df.empty or len(df) < window:
            return 0, "未知", 0.3
        
        # 使用最近window天的数据进行线性回归
        recent = df.tail(window)
        x = np.arange(len(recent))
        y = recent['close'].values
        
        # 线性拟合
        coeffs = np.polyfit(x, y, 1)
        slope = coeffs[0]
        
        latest_price = y[-1]
        predicted_price = latest_price + slope * forecast_days
        change_pct = (predicted_price - latest_price) / latest_price * 100
        
        # 根据R²计算置信度
        y_pred = np.polyval(coeffs, x)
        ss_res = np.sum((y - y_pred) ** 2)
        ss_tot = np.sum((y - np.mean(y)) ** 2)
        r_squared = 1 - (ss_res / ss_tot)
        confidence = min(0.5 + r_squared * 0.4, 0.8)  # 置信度0.5-0.8之间
        
        if change_pct > 0.5:
            direction = "上升"
        elif change_pct < -0.5:
            direction = "下降"
        else:
            direction = "盘整"
        
        return change_pct, direction, confidence
    
    @staticmethod
    def macd_based_prediction(df: pd.DataFrame) -> Tuple[float, str, float]:
        """
        基于MACD的预测
        
        Args:
            df: 包含MACD指标的DataFrame
        
        Returns:
            (预测涨跌幅, 预测方向, 置信度)
        """
        if df.empty or len(df) < 2:
            return 0, "未知", 0.3
        
        latest = df.iloc[-1]
        prev = df.iloc[-2]
        
        macd = latest.get('macd', np.nan)
        macd_signal = latest.get('macd_signal', np.nan)
        macd_diff = latest.get('macd_diff', np.nan)
        
        if any(pd.isna(x) for x in [macd, macd_signal, macd_diff]):
            return 0, "未知", 0.3
        
        prev_macd_diff = prev.get('macd_diff', np.nan)
        
        confidence = 0.55
        change_pct = 0
        
        # MACD 金叉信号
        if pd.notna(prev_macd_diff) and prev_macd_diff < 0 and macd_diff > 0:
            # 金叉，看涨
            change_pct = 1.2
            direction = "上升"
            confidence = 0.70
        # MACD 死叉信号
        elif pd.notna(prev_macd_diff) and prev_macd_diff > 0 and macd_diff < 0:
            # 死叉，看跌
            change_pct = -1.2
            direction = "下降"
            confidence = 0.70
        # MACD为正且在上升
        elif macd > 0 and macd > macd_signal:
            change_pct = 0.8
            direction = "上升"
            confidence = 0.60
        # MACD为负且在下降
        elif macd < 0 and macd < macd_signal:
            change_pct = -0.8
            direction = "下降"
            confidence = 0.60
        else:
            direction = "盘整"
        
        return change_pct, direction, confidence
    
    @staticmethod
    def ensemble_prediction(df: pd.DataFrame) -> Tuple[float, str, float]:
        """
        集合预测 - 综合多个预测模型
        
        Args:
            df: 包含技术指标的DataFrame
        
        Returns:
            (综合预测涨跌幅, 综合预测方向, 综合置信度)
        """
        # 调用多个预测模型
        ma_pred, ma_dir, ma_conf = TrendPredictor.simple_ma_prediction(df)
        lr_pred, lr_dir, lr_conf = TrendPredictor.linear_regression_prediction(df)
        macd_pred, macd_dir, macd_conf = TrendPredictor.macd_based_prediction(df)
        
        # 加权平均预测涨跌幅
        avg_change_pct = (
            ma_pred * 0.35 +
            lr_pred * 0.35 +
            macd_pred * 0.30
        )
        
        # 综合置信度
        avg_confidence = (
            ma_conf * 0.35 +
            lr_conf * 0.35 +
            macd_conf * 0.30
        )
        
        # 确定方向
        if avg_change_pct > 0.5:
            direction = "上升"
        elif avg_change_pct < -0.5:
            direction = "下降"
        else:
            direction = "盘整"
        
        return round(avg_change_pct, 2), direction, round(avg_confidence, 2)
    
    @staticmethod
    def predict_with_indicators(df: pd.DataFrame) -> Dict:
        """
        基于多种指标进行综合预测
        
        Args:
            df: 包含完整技术指标的DataFrame
        
        Returns:
            预测结果字典
        """
        if df.empty:
            return {
                'predicted_change_pct': 0,
                'predicted_direction': '未知',
                'confidence': 0,
                'ma_prediction': {'change': 0, 'direction': '未知', 'confidence': 0},
                'lr_prediction': {'change': 0, 'direction': '未知', 'confidence': 0},
                'macd_prediction': {'change': 0, 'direction': '未知', 'confidence': 0},
            }
        
        # 单个模型预测
        ma_change, ma_dir, ma_conf = TrendPredictor.simple_ma_prediction(df)
        lr_change, lr_dir, lr_conf = TrendPredictor.linear_regression_prediction(df)
        macd_change, macd_dir, macd_conf = TrendPredictor.macd_based_prediction(df)
        
        # 集合预测
        ensemble_change, ensemble_dir, ensemble_conf = TrendPredictor.ensemble_prediction(df)
        
        return {
            'predicted_change_pct': ensemble_change,
            'predicted_direction': ensemble_dir,
            'confidence': ensemble_conf,
            'ma_prediction': {
                'change': ma_change,
                'direction': ma_dir,
                'confidence': ma_conf
            },
            'lr_prediction': {
                'change': lr_change,
                'direction': lr_dir,
                'confidence': lr_conf
            },
            'macd_prediction': {
                'change': macd_change,
                'direction': macd_dir,
                'confidence': macd_conf
            },
        }
