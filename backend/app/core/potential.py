"""
股票潜力值评分模块
"""
import pandas as pd
import numpy as np
from typing import Dict, Tuple
from app.core.indicators import TechnicalIndicators

class PotentialScorer:
    """股票潜力值评分类"""
    
    # 评分权重配置
    TREND_WEIGHT = 0.25      # 趋势评分权重
    MOMENTUM_WEIGHT = 0.30   # 动量评分权重
    VOLUME_WEIGHT = 0.20     # 成交量评分权重
    FINANCIAL_WEIGHT = 0.25  # 财务评分权重
    
    @staticmethod
    def calculate_trend_score(df: pd.DataFrame) -> float:
        """
        计算趋势评分 (0-100)
        
        评分规则:
        - 价格 > MA20: +20分
        - 价格 > MA10: +20分
        - 价格 > MA5: +15分
        - 短期均线排列完美 (MA5>MA10>MA20): +15分
        
        Args:
            df: 包含close和均线数据的DataFrame
        
        Returns:
            趋势评分 (0-100)
        """
        if df.empty or 'close' not in df.columns:
            return 0
        
        latest = df.iloc[-1]
        score = 0
        
        # 价格与均线的关系
        if pd.notna(latest.get('ma20')) and latest['close'] > latest['ma20']:
            score += 20
        
        if pd.notna(latest.get('ma10')) and latest['close'] > latest['ma10']:
            score += 20
        
        if pd.notna(latest.get('ma5')) and latest['close'] > latest['ma5']:
            score += 15
        
        # 均线排列
        if all(pd.notna(latest.get(ma)) for ma in ['ma5', 'ma10', 'ma20']):
            if latest['ma5'] > latest['ma10'] > latest['ma20']:
                score += 15
        
        return min(score, 100)
    
    @staticmethod
    def calculate_momentum_score(df: pd.DataFrame) -> float:
        """
        计算动量评分 (0-100)
        
        评分规则:
        - RSI < 30: +30分 (超卖)
        - RSI > 70: -20分 (超买)
        - RSI 30-70: +15分 (正常)
        - MACD > 0 且在上升: +20分
        - KDJ K < 20: +15分 (超卖信号)
        - KDJ K > 80: -10分 (超买信号)
        
        Args:
            df: 包含技术指标数据的DataFrame
        
        Returns:
            动量评分 (0-100)
        """
        if df.empty:
            return 0
        
        latest = df.iloc[-1]
        score = 0
        
        # RSI 评分
        rsi = latest.get('rsi', np.nan)
        if pd.notna(rsi):
            if rsi < 30:
                score += 30  # 超卖，买入信号
            elif rsi > 70:
                score -= 20  # 超买，卖出信号
            else:
                score += 15  # 正常范围
        
        # MACD 评分
        macd = latest.get('macd', np.nan)
        macd_signal = latest.get('macd_signal', np.nan)
        if pd.notna(macd) and pd.notna(macd_signal):
            if macd > macd_signal > 0:
                score += 20  # MACD金叉且为正
            elif macd > 0:
                score += 10  # MACD为正
        
        # KDJ 评分
        kdj_k = latest.get('kdj_k', np.nan)
        if pd.notna(kdj_k):
            if kdj_k < 20:
                score += 15  # 超卖
            elif kdj_k > 80:
                score -= 10  # 超买
        
        return max(min(score, 100), 0)
    
    @staticmethod
    def calculate_volume_score(df: pd.DataFrame) -> float:
        """
        计算成交量评分 (0-100)
        
        评分规则:
        - 最近5日成交量 > 20日均线: +40分 (放量)
        - 最近5日成交量 > 20日均线 80%: +25分
        - 最近5日成交量 > 20日均线 60%: +15分
        - 成交量在下降: -20分
        
        Args:
            df: 包含成交量数据的DataFrame
        
        Returns:
            成交量评分 (0-100)
        """
        if df.empty or 'volume' not in df.columns:
            return 0
        
        latest = df.iloc[-1]
        score = 0
        
        volume_ma20 = latest.get('volume_ma20', np.nan)
        volume_ma5 = latest.get('volume_ma5', np.nan)
        
        if pd.notna(volume_ma20) and pd.notna(volume_ma5):
            if volume_ma5 > volume_ma20:
                score += 40  # 明显放量
            elif volume_ma5 > volume_ma20 * 0.8:
                score += 25  # 温和放量
            elif volume_ma5 > volume_ma20 * 0.6:
                score += 15  # 略有放量
            else:
                score -= 20  # 成交量萎缩
        
        return max(min(score, 100), 0)
    
    @staticmethod
    def calculate_financial_score(pe: float = None, pb: float = None, 
                                 gross_margin: float = None) -> float:
        """
        计算财务评分 (0-100)
        
        评分规则:
        - PE 在10-20之间: +25分
        - PE < 10: +35分 (低估)
        - PE > 40: -20分 (高估)
        - PB < 1: +25分 (破净)
        - PB 1-3: +15分
        - PB > 3: -10分
        - 毛利率 > 30%: +25分
        
        Args:
            pe: 市盈率
            pb: 市净率
            gross_margin: 毛利率
        
        Returns:
            财务评分 (0-100)
        """
        score = 0
        
        # PE 评分
        if pe is not None and pe > 0:
            if pe < 10:
                score += 35
            elif pe <= 20:
                score += 25
            elif pe <= 40:
                score += 10
            else:
                score -= 20
        
        # PB 评分
        if pb is not None and pb > 0:
            if pb < 1:
                score += 25  # 破净
            elif pb <= 3:
                score += 15
            else:
                score -= 10
        
        # 毛利率评分
        if gross_margin is not None and gross_margin > 0:
            if gross_margin > 30:
                score += 25
            elif gross_margin > 20:
                score += 15
            else:
                score += 5
        
        return max(min(score, 100), 0)
    
    @staticmethod
    def calculate_potential_score(df: pd.DataFrame, 
                                 pe: float = None, 
                                 pb: float = None,
                                 gross_margin: float = None) -> Tuple[float, Dict]:
        """
        计算综合潜力值 (0-100)
        
        Args:
            df: 包含技术指标数据的DataFrame
            pe: 市盈率
            pb: 市净率
            gross_margin: 毛利率
        
        Returns:
            (综合潜力值, 各项评分字典)
        """
        # 计算各项评分
        trend_score = PotentialScorer.calculate_trend_score(df)
        momentum_score = PotentialScorer.calculate_momentum_score(df)
        volume_score = PotentialScorer.calculate_volume_score(df)
        financial_score = PotentialScorer.calculate_financial_score(pe, pb, gross_margin)
        
        # 加权计算综合评分
        potential_score = (
            trend_score * PotentialScorer.TREND_WEIGHT +
            momentum_score * PotentialScorer.MOMENTUM_WEIGHT +
            volume_score * PotentialScorer.VOLUME_WEIGHT +
            financial_score * PotentialScorer.FINANCIAL_WEIGHT
        )
        
        scores = {
            'potential_score': round(potential_score, 2),
            'trend_score': round(trend_score, 2),
            'momentum_score': round(momentum_score, 2),
            'volume_score': round(volume_score, 2),
            'financial_score': round(financial_score, 2),
        }
        
        return potential_score, scores
    
    @staticmethod
    def generate_recommendation(potential_score: float, 
                               predicted_change_pct: float) -> str:
        """
        根据潜力值和预测涨幅生成买卖建议
        
        Args:
            potential_score: 潜力值 (0-100)
            predicted_change_pct: 预测涨跌幅 (%)
        
        Returns:
            买卖建议字符串
        """
        if potential_score > 75 and predicted_change_pct > 2:
            return "强烈买入"
        elif potential_score > 65 and predicted_change_pct > 0.5:
            return "买入"
        elif potential_score < 35 or predicted_change_pct < -1:
            return "卖出"
        elif potential_score < 45 or predicted_change_pct < -0.5:
            return "减持"
        else:
            return "持有"
