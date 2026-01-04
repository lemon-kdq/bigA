"""
数据库模型定义
"""
from datetime import datetime
from sqlalchemy import Column, String, Float, Date, DateTime, Integer
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class StockHistory(Base):
    """股票历史行情表"""
    __tablename__ = "stock_history"
    
    ts_code = Column(String(20), primary_key=True)
    trade_date = Column(Date, primary_key=True)
    open = Column(Float, comment="开盘价")
    high = Column(Float, comment="最高价")
    low = Column(Float, comment="最低价")
    close = Column(Float, comment="收盘价")
    volume = Column(Float, comment="成交量")
    amount = Column(Float, comment="成交额")
    change_pct = Column(Float, comment="涨跌幅(%)")
    created_at = Column(DateTime, default=datetime.utcnow)
    
    __table_args__ = {
        'comment': '股票历史行情数据',
        'extend_existing': True
    }

class StockPotential(Base):
    """股票潜力值表"""
    __tablename__ = "stock_potential"
    
    ts_code = Column(String(20), primary_key=True)
    trade_date = Column(Date, primary_key=True)
    
    # 潜力值评分 (0-100)
    potential_score = Column(Float, comment="综合潜力值")
    trend_score = Column(Float, comment="趋势评分")
    momentum_score = Column(Float, comment="动量评分")
    volume_score = Column(Float, comment="成交量评分")
    financial_score = Column(Float, comment="财务评分")
    
    # 预测数据
    predicted_change_pct = Column(Float, comment="预测涨跌幅(%)")
    predicted_direction = Column(String(10), comment="预测方向(上升/下降/盘整)")
    
    # 建议
    recommendation = Column(String(50), comment="买卖建议")
    confidence = Column(Float, comment="预测置信度")
    
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    __table_args__ = {
        'comment': '股票潜力值和预测数据',
        'extend_existing': True
    }

class StockInfo(Base):
    """股票基础信息表"""
    __tablename__ = "stock_info"
    
    ts_code = Column(String(20), primary_key=True)
    symbol = Column(String(20), comment="股票代码")
    name = Column(String(50), comment="股票名称")
    area = Column(String(50), comment="地区")
    industry = Column(String(50), comment="行业")
    market = Column(String(20), comment="市场")
    list_date = Column(Date, comment="上市日期")
    
    # 最新财务数据
    pe = Column(Float, comment="市盈率")
    pb = Column(Float, comment="市净率")
    gross_margin = Column(Float, comment="毛利率")
    net_margin = Column(Float, comment="净利率")
    
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    __table_args__ = {
        'comment': '股票基础信息',
        'extend_existing': True
    }

class TechnicalIndicators(Base):
    """技术指标表"""
    __tablename__ = "technical_indicators"
    
    ts_code = Column(String(20), primary_key=True)
    trade_date = Column(Date, primary_key=True)
    
    # 均线指标
    ma5 = Column(Float, comment="5日均线")
    ma10 = Column(Float, comment="10日均线")
    ma20 = Column(Float, comment="20日均线")
    
    # 摆动指标
    rsi = Column(Float, comment="RSI指标")
    
    # MACD 指标
    macd = Column(Float, comment="MACD值")
    macd_signal = Column(Float, comment="MACD信号线")
    macd_diff = Column(Float, comment="MACD差值")
    
    # KDJ 指标
    kdj_k = Column(Float, comment="KDJ的K值")
    kdj_d = Column(Float, comment="KDJ的D值")
    kdj_j = Column(Float, comment="KDJ的J值")
    
    # 布林带
    bb_upper = Column(Float, comment="布林带上轨")
    bb_mid = Column(Float, comment="布林带中轨")
    bb_lower = Column(Float, comment="布林带下轨")
    
    # 成交量指标
    volume_ma5 = Column(Float, comment="5日成交量均线")
    volume_ma20 = Column(Float, comment="20日成交量均线")
    
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    __table_args__ = {
        'comment': '技术指标数据',
        'extend_existing': True
    }
