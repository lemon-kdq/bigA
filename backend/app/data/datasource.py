"""
数据源接口 - AkShare / TuShare
"""
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from typing import List, Optional
import asyncio

class DataSource:
    """数据源基类"""
    
    @staticmethod
    def get_stock_list() -> List[dict]:
        """获取A股股票列表"""
        try:
            import akshare as ak
            # 获取沪深京A股列表
            df = ak.stock_info_a_sina()
            stocks = []
            for _, row in df.iterrows():
                stocks.append({
                    'ts_code': row.get('code'),
                    'name': row.get('name'),
                    'price': float(row.get('price', 0)),
                    'change_pct': float(row.get('changepercent', 0))
                })
            return stocks
        except Exception as e:
            print(f"❌ 获取股票列表失败: {e}")
            return []
    
    @staticmethod
    def get_stock_history(ts_code: str, start_date: str = None, end_date: str = None) -> Optional[pd.DataFrame]:
        """
        获取股票历史行情数据
        
        Args:
            ts_code: 股票代码 (e.g., '600000')
            start_date: 开始日期 (YYYY-MM-DD)
            end_date: 结束日期 (YYYY-MM-DD)
        
        Returns:
            包含OHLCV数据的DataFrame
        """
        try:
            import akshare as ak
            
            if not start_date:
                start_date = (datetime.now() - timedelta(days=365)).strftime('%Y%m%d')
            else:
                start_date = start_date.replace('-', '')
            
            if not end_date:
                end_date = datetime.now().strftime('%Y%m%d')
            else:
                end_date = end_date.replace('-', '')
            
            # 获取数据
            df = ak.stock_zh_a_hist(
                symbol=ts_code,
                start_date=start_date,
                end_date=end_date,
                adjust="qfq"  # 前复权
            )
            
            # 标准化列名
            df.columns = ['trade_date', 'open', 'close', 'high', 'low', 
                         'volume', 'amount', 'change_pct']
            df['trade_date'] = pd.to_datetime(df['trade_date'])
            df['ts_code'] = ts_code
            
            return df.sort_values('trade_date')
        
        except Exception as e:
            print(f"❌ 获取股票历史数据失败 ({ts_code}): {e}")
            return None
    
    @staticmethod
    def get_real_time_price(ts_code: str) -> Optional[dict]:
        """
        获取实时股票价格
        
        Args:
            ts_code: 股票代码
        
        Returns:
            包含价格、涨跌幅等信息的字典
        """
        try:
            import akshare as ak
            
            df = ak.stock_info_a_sina()
            stock = df[df['code'] == ts_code]
            
            if stock.empty:
                return None
            
            row = stock.iloc[0]
            return {
                'ts_code': ts_code,
                'price': float(row['price']),
                'change_pct': float(row['changepercent']),
                'volume': float(row.get('volume', 0)),
                'amount': float(row.get('amount', 0)),
                'timestamp': datetime.now().isoformat()
            }
        except Exception as e:
            print(f"❌ 获取实时价格失败 ({ts_code}): {e}")
            return None
    
    @staticmethod
    def get_stock_financial(ts_code: str) -> Optional[dict]:
        """
        获取股票财务数据 (PE, PB, 毛利率等)
        
        Args:
            ts_code: 股票代码
        
        Returns:
            财务数据字典
        """
        try:
            import akshare as ak
            
            # 获取市场数据和基础指标
            df = ak.stock_info_a_sina()
            stock = df[df['code'] == ts_code]
            
            if stock.empty:
                return None
            
            row = stock.iloc[0]
            
            return {
                'ts_code': ts_code,
                'pe': float(row.get('pe', 0)) if row.get('pe') != '无' else None,
                'pb': float(row.get('pb', 0)) if row.get('pb') != '无' else None,
                'updated_at': datetime.now().isoformat()
            }
        except Exception as e:
            print(f"❌ 获取财务数据失败 ({ts_code}): {e}")
            return None

class MockDataSource:
    """模拟数据源（用于测试，无需真实API）"""
    
    @staticmethod
    def get_stock_list() -> List[dict]:
        """返回模拟股票列表"""
        return [
            {'ts_code': '600000', 'name': '浦发银行', 'price': 10.5, 'change_pct': 1.2},
            {'ts_code': '600008', 'name': '首创股份', 'price': 4.8, 'change_pct': -0.5},
            {'ts_code': '600009', 'name': '上海机场', 'price': 42.3, 'change_pct': 2.1},
            {'ts_code': '600010', 'name': '包钢股份', 'price': 2.15, 'change_pct': 0.8},
            {'ts_code': '600011', 'name': '华能国际', 'price': 5.2, 'change_pct': -1.3},
        ]
    
    @staticmethod
    def get_stock_history(ts_code: str, start_date: str = None, end_date: str = None) -> Optional[pd.DataFrame]:
        """返回模拟历史数据"""
        dates = pd.date_range(end=datetime.now(), periods=100, freq='D')
        np.random.seed(hash(ts_code) % (2**32))
        
        df = pd.DataFrame({
            'trade_date': dates,
            'open': 10 + np.cumsum(np.random.randn(100) * 0.5),
            'high': 11 + np.cumsum(np.random.randn(100) * 0.5),
            'low': 9 + np.cumsum(np.random.randn(100) * 0.5),
            'close': 10.5 + np.cumsum(np.random.randn(100) * 0.5),
            'volume': np.random.randint(10000000, 100000000, 100),
            'amount': np.random.randint(100000000, 1000000000, 100),
            'ts_code': ts_code
        })
        
        df['change_pct'] = df['close'].pct_change() * 100
        return df.sort_values('trade_date')
    
    @staticmethod
    def get_real_time_price(ts_code: str) -> Optional[dict]:
        """返回模拟实时价格"""
        prices = {
            '600000': 10.5,
            '600008': 4.8,
            '600009': 42.3,
            '600010': 2.15,
            '600011': 5.2,
        }
        return {
            'ts_code': ts_code,
            'price': prices.get(ts_code, 10.0),
            'change_pct': np.random.uniform(-2, 2),
            'volume': np.random.randint(10000000, 100000000),
            'timestamp': datetime.now().isoformat()
        }
