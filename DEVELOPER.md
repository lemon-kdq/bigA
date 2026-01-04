# 开发者指南

## 🎯 项目概览

**A股潜力股Web App** 是一个完整的股票分析平台，集成了实时行情、技术指标、潜力评分、趋势预测和买卖建议功能。

## 📚 文档导航

- [快速开始](./QUICKSTART.md) - 5分钟快速上手
- [架构设计](./docs/ARCHITECTURE.md) - 深度架构说明
- [API文档](http://localhost:8000/docs) - Swagger交互式文档

## 🏗️ 核心概念

### 1. 潜力值评分 (0-100)

综合评估股票的投资价值：

```
潜力值 = 趋势评分×25% + 动量评分×30% + 成交量评分×20% + 财务评分×25%
```

**评分含义**：
- 75-100: 强势股，强烈买入
- 65-75: 较强势，买入
- 45-65: 中等，持有
- 35-45: 弱势，减持
- 0-35: 极弱，卖出

### 2. 技术指标

| 指标 | 周期 | 用途 |
|------|------|------|
| MA (移动平均线) | 5, 10, 20 | 判断趋势 |
| RSI | 14 | 超买超卖 |
| MACD | 12, 26, 9 | 趋势和动量 |
| KDJ | 9 | 反转点 |
| Bollinger Bands | 20 | 波动性 |

### 3. 预测模型

采用**集合预测**（Ensemble），综合三种模型：
- 简单MA预测 (35%)
- 线性回归预测 (35%)
- MACD预测 (30%)

## 🛠️ 开发指南

### 添加新的技术指标

1. **在 `app/core/indicators.py` 中实现**

```python
@staticmethod
def calculate_new_indicator(df: pd.DataFrame) -> pd.DataFrame:
    """计算新指标"""
    df['new_indicator'] = ...
    return df
```

2. **在 `calculate_all_indicators()` 中调用**

```python
df = TechnicalIndicators.calculate_new_indicator(df)
```

3. **在数据库模型中添加字段**

编辑 `app/data/models.py` 的 `TechnicalIndicators` 表

4. **在API响应中暴露数据**

编辑 `app/api/analysis.py` 的响应数据结构

### 修改潜力值算法

编辑 `app/core/potential.py` 中的 `PotentialScorer` 类：

```python
@staticmethod
def calculate_trend_score(df: pd.DataFrame) -> float:
    """修改趋势评分逻辑"""
    # 修改这里的评分规则
```

### 改进预测模型

在 `app/core/prediction.py` 中：

```python
@staticmethod
def new_prediction_method(df: pd.DataFrame) -> Tuple[float, str, float]:
    """实现新的预测方法"""
    # 返回 (预测涨跌幅, 方向, 置信度)
```

然后在 `ensemble_prediction()` 中添加权重：

```python
avg_change_pct = (
    method1 * 0.3 +
    method2 * 0.3 +
    new_method * 0.4  # 新方法
)
```

## 📊 数据库操作

### 直接操作数据库

```python
from app.data.database import SessionLocal
from app.data.models import StockHistory

db = SessionLocal()
try:
    # 查询
    records = db.query(StockHistory).filter(
        StockHistory.ts_code == '600000'
    ).all()
    
    # 添加
    new_record = StockHistory(...)
    db.add(new_record)
    db.commit()
finally:
    db.close()
```

### 初始化数据库

```bash
# 删除现有数据库
rm ai_stocking.db

# 重启后端服务自动重建
python run.py
```

## 🚀 扩展功能

### 1. 实时数据推送 (WebSocket)

实现WebSocket连接推送实时数据：

```python
from fastapi import WebSocket

@app.websocket("/ws/stock/{ts_code}")
async def websocket_endpoint(websocket: WebSocket, ts_code: str):
    await websocket.accept()
    # 定期推送数据
```

### 2. 机器学习模型

集成scikit-learn或TensorFlow：

```python
from sklearn.ensemble import RandomForestRegressor
from tensorflow import keras

# 训练模型预测股价
model = RandomForestRegressor()
model.fit(X_train, y_train)
```

### 3. 投资组合管理

添加用户账户和投资组合追踪：

```python
class Portfolio:
    - user_id
    - stocks (M2M)
    - performance_metrics
```

### 4. 量化交易策略

实现自动交易策略：

```python
class TradingStrategy:
    - execute()
    - backtest()
    - analyze_returns()
```

## 🧪 测试

### 单元测试

创建 `backend/tests/` 目录：

```python
# tests/test_indicators.py
import pytest
from app.core.indicators import TechnicalIndicators

def test_calculate_ma():
    # 测试代码
    pass
```

运行测试：
```bash
pytest backend/tests/
```

### API测试

```bash
# 测试股票列表API
curl http://localhost:8000/api/stocks/list

# 测试潜力值API
curl http://localhost:8000/api/analysis/600000/potential
```

## 🔒 安全建议

1. **输入验证**
   ```python
   from pydantic import BaseModel, validator
   
   class StockRequest(BaseModel):
       ts_code: str = Field(..., regex=r'^\d{6}$')
   ```

2. **API认证** (可选)
   ```python
   from fastapi.security import HTTPBearer
   
   security = HTTPBearer()
   
   @app.get("/api/protected")
   async def protected(credentials = Depends(security)):
       pass
   ```

3. **速率限制**
   ```python
   from slowapi import Limiter
   
   limiter = Limiter(key_func=get_remote_address)
   
   @app.get("/api/stocks")
   @limiter.limit("10/minute")
   async def get_stocks():
       pass
   ```

4. **环境变量**
   - 不提交敏感信息到版本控制
   - 使用 `.env.example` 作为模板

## 📈 性能优化

### 1. 数据库优化

```python
# 添加索引
class StockHistory(Base):
    __table_args__ = (
        Index('idx_ts_code_date', 'ts_code', 'trade_date'),
    )

# 批量插入
db.bulk_insert_mappings(StockHistory, data_list)
```

### 2. 缓存策略

```python
from functools import lru_cache

@lru_cache(maxsize=128)
def calculate_potential(ts_code: str):
    # 缓存计算结果
    pass
```

### 3. 异步处理

```python
import asyncio

async def process_stocks(stocks: List[str]):
    tasks = [process_single(ts_code) for ts_code in stocks]
    await asyncio.gather(*tasks)
```

## 🐛 调试

### 后端调试

```python
# 在 app/main.py 中启用详细日志
import logging

logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

logger.debug(f"Processing stock: {ts_code}")
```

### 前端调试

```javascript
// 在浏览器控制台
console.log('调试信息:', data);

// 使用浏览器开发者工具
// F12 → Network → 查看API调用
// F12 → Console → 查看JS错误
```

## 📝 代码规范

### Python

```python
# 遵循PEP 8规范
# 使用黑色格式化
black backend/

# 使用flake8检查
flake8 backend/

# 使用mypy进行类型检查
mypy backend/
```

### JavaScript

```javascript
// 使用ESLint
npx eslint frontend/js/

// 使用Prettier格式化
npx prettier --write frontend/js/
```

## 🔄 版本控制

```bash
# 创建特性分支
git checkout -b feature/new-indicator

# 提交更改
git commit -m "feat: 添加新的技术指标"

# 合并到主分支
git checkout main
git merge feature/new-indicator
```

## 📦 部署

### Docker 部署

创建 `Dockerfile`：

```dockerfile
FROM python:3.9

WORKDIR /app
COPY backend/requirements.txt .
RUN pip install -r requirements.txt

COPY backend/ .
EXPOSE 8000

CMD ["python", "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0"]
```

构建和运行：
```bash
docker build -t ai-stocking .
docker run -p 8000:8000 ai-stocking
```

### 云部署

支持部署到：
- Heroku
- AWS (EC2, Elastic Beanstalk)
- Azure (App Service)
- Google Cloud (App Engine)
- 阿里云 (ECS)

## 📞 获取帮助

1. 查看API文档: http://localhost:8000/docs
2. 查看架构文档: docs/ARCHITECTURE.md
3. 查看源代码注释
4. 检查后端日志输出

---

**最后修改**: 2026年1月4日
**版本**: 1.0.0
