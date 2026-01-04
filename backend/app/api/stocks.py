"""
股票列表和基础信息API
"""
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime
from app.data.database import get_db
from app.data.models import StockInfo, StockHistory, StockPotential
from app.data.datasource import MockDataSource

router = APIRouter()

@router.get("/list")
async def get_stocks_list(
    db: Session = Depends(get_db),
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100)
) -> dict:
    """
    获取A股股票列表
    
    返回结果中包含最新的股票基础信息和价格数据
    """
    try:
        # 先从模拟数据源获取（生产环境可改为实际API）
        stocks = MockDataSource.get_stock_list()
        
        # 可选：从数据库获取额外的潜力值数据
        total = len(stocks)
        stocks_page = stocks[skip: skip + limit]
        
        return {
            "status": "success",
            "data": stocks_page,
            "total": total,
            "skip": skip,
            "limit": limit
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{ts_code}/info")
async def get_stock_info(
    ts_code: str,
    db: Session = Depends(get_db)
) -> dict:
    """
    获取单只股票的详细基础信息
    
    Args:
        ts_code: 股票代码 (e.g., '600000')
    """
    try:
        stock = db.query(StockInfo).filter(StockInfo.ts_code == ts_code).first()
        
        if not stock:
            return {
                "status": "not_found",
                "message": f"股票 {ts_code} 信息未找到"
            }
        
        return {
            "status": "success",
            "data": {
                "ts_code": stock.ts_code,
                "symbol": stock.symbol,
                "name": stock.name,
                "area": stock.area,
                "industry": stock.industry,
                "market": stock.market,
                "list_date": stock.list_date.isoformat() if stock.list_date else None,
                "pe": stock.pe,
                "pb": stock.pb,
                "gross_margin": stock.gross_margin,
                "net_margin": stock.net_margin,
                "updated_at": stock.updated_at.isoformat() if stock.updated_at else None
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{ts_code}/latest")
async def get_latest_stock_price(
    ts_code: str,
    db: Session = Depends(get_db)
) -> dict:
    """
    获取股票最新价格信息
    """
    try:
        # 获取最新的历史记录
        latest = db.query(StockHistory).filter(
            StockHistory.ts_code == ts_code
        ).order_by(StockHistory.trade_date.desc()).first()
        
        if not latest:
            # 从模拟数据源获取
            price_data = MockDataSource.get_real_time_price(ts_code)
            if not price_data:
                raise HTTPException(status_code=404, detail=f"股票 {ts_code} 数据未找到")
            
            return {
                "status": "success",
                "data": price_data
            }
        
        return {
            "status": "success",
            "data": {
                "ts_code": latest.ts_code,
                "trade_date": latest.trade_date.isoformat(),
                "open": latest.open,
                "high": latest.high,
                "low": latest.low,
                "close": latest.close,
                "volume": latest.volume,
                "amount": latest.amount,
                "change_pct": latest.change_pct
            }
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{ts_code}/history")
async def get_stock_history(
    ts_code: str,
    start_date: Optional[str] = Query(None, description="开始日期 YYYY-MM-DD"),
    end_date: Optional[str] = Query(None, description="结束日期 YYYY-MM-DD"),
    limit: int = Query(100, ge=1, le=500, description="最多返回条数"),
    db: Session = Depends(get_db)
) -> dict:
    """
    获取股票历史K线数据
    
    Args:
        ts_code: 股票代码
        start_date: 开始日期 (可选)
        end_date: 结束日期 (可选)
        limit: 最多返回条数
    
    Returns:
        包含OHLCV数据的历史记录
    """
    try:
        query = db.query(StockHistory).filter(StockHistory.ts_code == ts_code)
        
        if start_date:
            query = query.filter(StockHistory.trade_date >= start_date)
        
        if end_date:
            query = query.filter(StockHistory.trade_date <= end_date)
        
        history = query.order_by(
            StockHistory.trade_date.desc()
        ).limit(limit).all()
        
        if not history:
            # 从模拟数据源获取
            import pandas as pd
            df = MockDataSource.get_stock_history(ts_code)
            if df is None or df.empty:
                raise HTTPException(status_code=404, detail=f"股票 {ts_code} 历史数据未找到")
            
            data = [
                {
                    "trade_date": row['trade_date'].strftime('%Y-%m-%d'),
                    "open": float(row['open']),
                    "high": float(row['high']),
                    "low": float(row['low']),
                    "close": float(row['close']),
                    "volume": float(row['volume']),
                    "amount": float(row['amount']),
                    "change_pct": float(row['change_pct']) if 'change_pct' in row else 0
                }
                for _, row in df.iterrows()
            ]
            
            return {
                "status": "success",
                "ts_code": ts_code,
                "count": len(data),
                "data": data
            }
        
        data = [
            {
                "trade_date": h.trade_date.isoformat(),
                "open": h.open,
                "high": h.high,
                "low": h.low,
                "close": h.close,
                "volume": h.volume,
                "amount": h.amount,
                "change_pct": h.change_pct
            }
            for h in reversed(history)
        ]
        
        return {
            "status": "success",
            "ts_code": ts_code,
            "count": len(data),
            "data": data
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/search")
async def search_stocks(
    keyword: str = Query(..., min_length=1, max_length=50, description="搜索关键词"),
    db: Session = Depends(get_db)
) -> dict:
    """
    搜索股票（按代码或名称）
    
    Args:
        keyword: 股票代码或名称
    """
    try:
        results = db.query(StockInfo).filter(
            (StockInfo.ts_code.contains(keyword)) | 
            (StockInfo.name.contains(keyword))
        ).limit(20).all()
        
        if not results:
            # 从模拟数据搜索
            stocks = MockDataSource.get_stock_list()
            results = [
                s for s in stocks 
                if keyword.lower() in str(s['ts_code']).lower() or 
                   keyword.lower() in s['name'].lower()
            ]
        
        data = [
            {
                "ts_code": r.ts_code if hasattr(r, 'ts_code') else r['ts_code'],
                "name": r.name if hasattr(r, 'name') else r['name'],
                "price": r.pe if hasattr(r, 'pe') else r.get('price', 0)
            }
            for r in results
        ]
        
        return {
            "status": "success",
            "keyword": keyword,
            "count": len(data),
            "data": data
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
