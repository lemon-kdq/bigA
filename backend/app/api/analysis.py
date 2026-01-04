"""
分析数据API - 技术指标、潜力值、预测等
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import Optional
import pandas as pd
from app.data.database import get_db
from app.data.models import StockHistory, StockPotential, TechnicalIndicators
from app.data.datasource import MockDataSource
from app.core.indicators import TechnicalIndicators as IndicatorsCalc
from app.core.potential import PotentialScorer
from app.core.prediction import TrendPredictor

router = APIRouter()

@router.get("/{ts_code}/indicators")
async def get_technical_indicators(
    ts_code: str,
    days: int = 100,
    db: Session = Depends(get_db)
) -> dict:
    """
    获取股票的技术指标数据
    
    Args:
        ts_code: 股票代码
        days: 获取最近N天的数据
    
    Returns:
        技术指标数据（MA, RSI, MACD, KDJ, 布林带等）
    """
    try:
        # 从数据库获取历史数据
        history = db.query(StockHistory).filter(
            StockHistory.ts_code == ts_code
        ).order_by(StockHistory.trade_date.desc()).limit(days).all()
        
        if not history:
            # 从模拟数据源获取
            df = MockDataSource.get_stock_history(ts_code)
            if df is None or df.empty:
                raise HTTPException(status_code=404, detail=f"股票 {ts_code} 数据未找到")
        else:
            # 转换为 DataFrame
            df = pd.DataFrame([
                {
                    'trade_date': h.trade_date,
                    'open': h.open,
                    'high': h.high,
                    'low': h.low,
                    'close': h.close,
                    'volume': h.volume,
                    'amount': h.amount
                }
                for h in reversed(history)
            ])
        
        # 计算技术指标
        df = IndicatorsCalc.calculate_all_indicators(df)
        
        # 获取最新指标值
        latest_indicators = IndicatorsCalc.get_latest_indicators(df)
        
        # 准备返回数据 - 只返回最近20条的指标值
        data_list = []
        for idx in range(max(0, len(df) - 20), len(df)):
            row = df.iloc[idx]
            data_list.append({
                'trade_date': row['trade_date'].strftime('%Y-%m-%d') if hasattr(row['trade_date'], 'strftime') else str(row['trade_date']),
                'close': float(row['close']),
                'ma5': float(row['ma5']) if pd.notna(row['ma5']) else None,
                'ma10': float(row['ma10']) if pd.notna(row['ma10']) else None,
                'ma20': float(row['ma20']) if pd.notna(row['ma20']) else None,
                'rsi': float(row['rsi']) if pd.notna(row['rsi']) else None,
                'macd': float(row['macd']) if pd.notna(row['macd']) else None,
                'kdj_k': float(row['kdj_k']) if pd.notna(row['kdj_k']) else None,
                'kdj_d': float(row['kdj_d']) if pd.notna(row['kdj_d']) else None,
            })
        
        return {
            "status": "success",
            "ts_code": ts_code,
            "latest": latest_indicators,
            "history": data_list
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{ts_code}/potential")
async def get_potential_score(
    ts_code: str,
    days: int = 100,
    db: Session = Depends(get_db)
) -> dict:
    """
    获取股票的潜力值评分
    
    Args:
        ts_code: 股票代码
        days: 用于计算的历史数据天数
    
    Returns:
        潜力值评分及各项子评分
    """
    try:
        # 获取历史数据
        history = db.query(StockHistory).filter(
            StockHistory.ts_code == ts_code
        ).order_by(StockHistory.trade_date.desc()).limit(days).all()
        
        if not history:
            df = MockDataSource.get_stock_history(ts_code)
            if df is None or df.empty:
                raise HTTPException(status_code=404, detail=f"股票 {ts_code} 数据未找到")
        else:
            df = pd.DataFrame([
                {
                    'trade_date': h.trade_date,
                    'open': h.open,
                    'high': h.high,
                    'low': h.low,
                    'close': h.close,
                    'volume': h.volume,
                    'amount': h.amount
                }
                for h in reversed(history)
            ])
        
        # 计算技术指标
        df = IndicatorsCalc.calculate_all_indicators(df)
        
        # 计算潜力值
        potential_score, scores = PotentialScorer.calculate_potential_score(df)
        
        return {
            "status": "success",
            "ts_code": ts_code,
            "potential_score": round(potential_score, 2),
            "scores": scores
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{ts_code}/prediction")
async def get_trend_prediction(
    ts_code: str,
    days: int = 100,
    db: Session = Depends(get_db)
) -> dict:
    """
    获取股票的趋势预测
    
    Args:
        ts_code: 股票代码
        days: 用于预测的历史数据天数
    
    Returns:
        趋势预测数据（预测涨跌幅、方向、置信度）
    """
    try:
        # 获取历史数据
        history = db.query(StockHistory).filter(
            StockHistory.ts_code == ts_code
        ).order_by(StockHistory.trade_date.desc()).limit(days).all()
        
        if not history:
            df = MockDataSource.get_stock_history(ts_code)
            if df is None or df.empty:
                raise HTTPException(status_code=404, detail=f"股票 {ts_code} 数据未找到")
        else:
            df = pd.DataFrame([
                {
                    'trade_date': h.trade_date,
                    'open': h.open,
                    'high': h.high,
                    'low': h.low,
                    'close': h.close,
                    'volume': h.volume,
                    'amount': h.amount
                }
                for h in reversed(history)
            ])
        
        # 计算技术指标
        df = IndicatorsCalc.calculate_all_indicators(df)
        
        # 进行预测
        prediction = TrendPredictor.predict_with_indicators(df)
        
        return {
            "status": "success",
            "ts_code": ts_code,
            "prediction": prediction
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{ts_code}/recommendation")
async def get_buy_sell_recommendation(
    ts_code: str,
    days: int = 100,
    db: Session = Depends(get_db)
) -> dict:
    """
    获取股票的买卖建议
    
    综合潜力值和趋势预测生成建议
    
    Args:
        ts_code: 股票代码
        days: 用于分析的历史数据天数
    
    Returns:
        买卖建议
    """
    try:
        # 获取历史数据
        history = db.query(StockHistory).filter(
            StockHistory.ts_code == ts_code
        ).order_by(StockHistory.trade_date.desc()).limit(days).all()
        
        if not history:
            df = MockDataSource.get_stock_history(ts_code)
            if df is None or df.empty:
                raise HTTPException(status_code=404, detail=f"股票 {ts_code} 数据未找到")
        else:
            df = pd.DataFrame([
                {
                    'trade_date': h.trade_date,
                    'open': h.open,
                    'high': h.high,
                    'low': h.low,
                    'close': h.close,
                    'volume': h.volume,
                    'amount': h.amount
                }
                for h in reversed(history)
            ])
        
        # 计算技术指标
        df = IndicatorsCalc.calculate_all_indicators(df)
        
        # 计算潜力值
        potential_score, scores = PotentialScorer.calculate_potential_score(df)
        
        # 获取预测
        prediction = TrendPredictor.predict_with_indicators(df)
        
        # 生成建议
        recommendation = PotentialScorer.generate_recommendation(
            potential_score,
            prediction['predicted_change_pct']
        )
        
        return {
            "status": "success",
            "ts_code": ts_code,
            "potential_score": round(potential_score, 2),
            "predicted_change_pct": prediction['predicted_change_pct'],
            "predicted_direction": prediction['predicted_direction'],
            "confidence": prediction['confidence'],
            "recommendation": recommendation,
            "detail": {
                "trend_score": scores['trend_score'],
                "momentum_score": scores['momentum_score'],
                "volume_score": scores['volume_score'],
                "financial_score": scores['financial_score'],
            }
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/")
async def get_analysis_status() -> dict:
    """分析API状态检查"""
    return {
        "status": "success",
        "message": "分析API运行正常",
        "available_endpoints": [
            "/analysis/{ts_code}/indicators - 获取技术指标",
            "/analysis/{ts_code}/potential - 获取潜力值",
            "/analysis/{ts_code}/prediction - 获取趋势预测",
            "/analysis/{ts_code}/recommendation - 获取买卖建议"
        ]
    }
