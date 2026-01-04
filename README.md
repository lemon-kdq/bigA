# A股潜力股 Web App

## 📊 项目概述
一个基于Python + FastAPI + ECharts的A股潜力股分析平台，集实时行情、技术指标、潜力评分、趋势预测、买卖建议于一体。

## 🏗️ 总体架构

```
+-----------------+         +---------------------+         +------------------+
|   前端界面      | <-----> |      后端API        | <-----> |  数据层 / 外部接口 |
+-----------------+         +---------------------+         +------------------+
| - 股票列表       |         | - 数据抓取          |         | - AkShare / TuShare|
| - K线图          |         | - 技术指标计算      |         | - 历史行情       |
| - 潜力值雷达图   |         | - 潜力值评分        |         | - 实时行情       |
| - 预测走势图     |         | - 趋势预测          |         | - 财务数据       |
| - 买卖建议表格   |         | - 买卖策略生成      |         | - 存储DB (SQLite)|
+-----------------+         +---------------------+         +------------------+
```

## 📁 项目结构

```
AI_Stocking/
├── backend/                   # 后端服务
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py           # FastAPI应用入口
│   │   ├── core/             # 核心业务逻辑
│   │   │   ├── __init__.py
│   │   │   ├── indicators.py # 技术指标计算
│   │   │   ├── potential.py  # 潜力值评分
│   │   │   └── prediction.py # 趋势预测
│   │   ├── data/             # 数据层
│   │   │   ├── __init__.py
│   │   │   ├── database.py   # 数据库连接和操作
│   │   │   ├── models.py     # 数据模型
│   │   │   └── datasource.py # 数据源（AkShare/TuShare）
│   │   └── api/              # API路由
│   │       ├── __init__.py
│   │       ├── stocks.py     # 股票列表API
│   │       └── analysis.py   # 分析数据API
│   ├── requirements.txt       # 依赖包
│   └── config.py            # 配置文件
├── frontend/                  # 前端应用
│   ├── index.html           # 主页面
│   ├── css/
│   │   └── style.css
│   └── js/
│       ├── main.js          # 主逻辑
│       └── charts.js        # ECharts配置
├── docs/                      # 文档
│   └── ARCHITECTURE.md        # 架构详细说明
└── README.md                  # 项目说明
```

## 🚀 快速开始

### 后端部署

```bash
cd backend
pip install -r requirements.txt
python -m app.main
```

访问 API 文档: http://localhost:8000/docs

### 前端访问

```bash
cd frontend
# 使用任意HTTP服务器，如 Python:
python -m http.server 3000
```

访问前端: http://localhost:3000

## 🔑 核心模块说明

### 1. 数据层 (Data Layer)
- **数据库**: SQLite 存储股票历史数据、技术指标、潜力值
- **数据源**: AkShare API 获取实时和历史行情
- **缓存策略**: 使用Redis缓存热点数据（可选）

### 2. 后端API (FastAPI)
提供RESTful接口：
- `GET /api/stocks` - 获取股票列表
- `GET /api/stocks/{ts_code}/history` - 获取K线数据
- `GET /api/stocks/{ts_code}/potential` - 获取潜力值评分
- `GET /api/stocks/{ts_code}/prediction` - 获取趋势预测

### 3. 前端界面 (ECharts + HTML/JS)
- **股票选择**: 搜索和筛选股票
- **K线图**: 显示价格、均线、成交量
- **潜力值雷达图**: 多维度综合评分
- **趋势预测图**: 预测走势曲线
- **买卖建议表格**: 策略推荐

### 4. 计算逻辑 (Core Logic)
#### 技术指标
- MA (均线): 5, 10, 20
- RSI (相对强弱指数)
- MACD (指数平滑移动平均线)
- KDJ (随机指标)
- Bollinger Bands (布林带)

#### 潜力值评分 (0-100)
- 趋势评分 (20分): 价格vs均线
- 动量评分 (30分): RSI、MACD、KDJ
- 成交量评分 (20分): 成交量趋势
- 财务评分 (30分): PE、PB、毛利率等

#### 趋势预测
- 简单: 5日均线方向
- 中级: 线性回归预测
- 高级: LSTM时间序列模型

#### 买卖建议逻辑
```
if 潜力值 > 70 and 预测涨幅 > 1%:
    建议 = "强烈买入"
elif 潜力值 > 60 and 预测涨幅 > 0%:
    建议 = "买入"
elif 潜力值 < 40 or 预测跌幅 > 0%:
    建议 = "卖出"
else:
    建议 = "持有"
```

## 📦 依赖包

- **FastAPI**: Web框架
- **pandas**: 数据处理
- **numpy**: 数值计算
- **akshare**: 行情数据源
- **sqlalchemy**: ORM框架
- **pydantic**: 数据验证
- **scikit-learn**: 机器学习（可选）
- **tensorflow**: 深度学习（LSTM，可选）

## 🛠️ 开发指南

### 添加新的技术指标
1. 在 `backend/app/core/indicators.py` 中实现
2. 在数据库中添加相应的列
3. 在API中暴露新的端点

### 优化潜力值算法
修改 `backend/app/core/potential.py` 中的评分逻辑

### 改进预测模型
在 `backend/app/core/prediction.py` 中实现更先进的算法

## 📈 性能优化

- ✅ 定时任务自动更新股票数据
- ✅ 使用缓存减少重复计算
- ✅ 异步API调用提高响应速度
- ✅ 数据库索引优化查询效率

## ⚠️ 免责声明

本项目仅供学习和研究使用，不构成投资建议。使用者需自行承担投资风险。

## 📝 License

MIT
