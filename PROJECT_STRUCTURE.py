"""
项目结构展示脚本
显示完整的项目文件树
"""

project_structure = """
AI_Stocking/                                    # 项目根目录
│
├── 📁 backend/                                 # 后端服务 (Python + FastAPI)
│   ├── 📁 app/                                 # 应用包
│   │   ├── 📁 api/                            # API 路由层
│   │   │   ├── __init__.py
│   │   │   ├── stocks.py                      # 股票信息API (5个端点)
│   │   │   └── analysis.py                    # 分析数据API (4个端点)
│   │   │
│   │   ├── 📁 core/                           # 核心业务逻辑
│   │   │   ├── __init__.py
│   │   │   ├── indicators.py                  # 技术指标计算 (5种指标)
│   │   │   ├── potential.py                   # 潜力值评分算法
│   │   │   └── prediction.py                  # 趋势预测模型 (3种模型)
│   │   │
│   │   ├── 📁 data/                           # 数据访问层
│   │   │   ├── __init__.py
│   │   │   ├── database.py                    # SQLAlchemy 配置
│   │   │   ├── models.py                      # 4个数据库模型表
│   │   │   └── datasource.py                  # AkShare/TuShare 接口
│   │   │
│   │   ├── __init__.py
│   │   └── main.py                            # FastAPI 应用入口
│   │
│   ├── config.py                              # 应用配置
│   ├── requirements.txt                       # Python 依赖包 (20+ 包)
│   └── README.md                              # 后端说明
│
├── 📁 frontend/                                # 前端应用 (HTML + JS + CSS)
│   ├── 📁 css/
│   │   └── style.css                          # 响应式UI样式 (1200+ 行)
│   │
│   ├── 📁 js/
│   │   ├── main.js                            # 主逻辑 (搜索、选择、数据加载)
│   │   └── charts.js                          # ECharts 配置 (5种图表)
│   │
│   └── index.html                             # 主页面
│
├── 📁 docs/                                    # 项目文档
│   └── ARCHITECTURE.md                        # 完整架构设计文档
│
├── 📄 README.md                                # 项目总览 (中文版)
├── 📄 QUICKSTART.md                            # 快速开始指南
├── 📄 DEVELOPER.md                             # 开发者指南
├── 📄 .env.example                             # 环境变量示例
├── 📄 run.py                                   # 启动脚本

█████████████████████████████████████████

📊 项目统计：

后端代码:
  - 核心模块: 3个 (indicators, potential, prediction)
  - API路由: 2个 (stocks, analysis)
  - 数据模型: 4个 (StockHistory, StockInfo, StockPotential, TechnicalIndicators)
  - 代码行数: 2000+ 行

前端代码:
  - HTML: 1个 (结构清晰)
  - CSS: 1200+ 行 (响应式布局)
  - JavaScript: 400+ 行 (逻辑完整)
  - 图表类型: 5种 (K线、雷达、预测、指标、等)

文档:
  - README: 项目总体说明
  - QUICKSTART: 5分钟快速上手
  - ARCHITECTURE: 深度架构设计
  - DEVELOPER: 开发者指南

█████████████████████████████████████████

🎯 核心功能：

1. 数据层 (Data Layer)
   ✓ SQLite 本地数据库
   ✓ AkShare 实时行情接口
   ✓ 模拟数据源支持

2. 技术指标计算
   ✓ MA (移动平均线)
   ✓ RSI (相对强弱指数)
   ✓ MACD (指数平滑移动平均)
   ✓ KDJ (随机指标)
   ✓ Bollinger Bands (布林带)

3. 潜力值评分
   ✓ 趋势评分 (25%)
   ✓ 动量评分 (30%)
   ✓ 成交量评分 (20%)
   ✓ 财务评分 (25%)

4. 趋势预测
   ✓ 简单MA预测 (35%)
   ✓ 线性回归预测 (35%)
   ✓ MACD预测 (30%)
   ✓ 集合预测

5. 买卖建议
   ✓ 强烈买入 / 买入 / 持有 / 减持 / 卖出
   ✓ 基于潜力值 + 预测涨跌幅

6. 用户界面
   ✓ 股票搜索和选择
   ✓ K线走势图
   ✓ 潜力值雷达图
   ✓ 趋势预测图
   ✓ 技术指标图表
   ✓ 买卖建议卡片

█████████████████████████████████████████

🚀 API 端点列表：

股票信息 API (/api/stocks):
  GET  /list                          获取股票列表
  GET  /{ts_code}/info               获取股票基础信息
  GET  /{ts_code}/latest             获取最新价格
  GET  /{ts_code}/history            获取历史K线数据
  GET  /search                       搜索股票

分析数据 API (/api/analysis):
  GET  /{ts_code}/indicators         获取技术指标
  GET  /{ts_code}/potential          获取潜力值评分
  GET  /{ts_code}/prediction         获取趋势预测
  GET  /{ts_code}/recommendation     获取买卖建议

系统 API:
  GET  /                             根路由
  GET  /health                       健康检查
  GET  /docs                         Swagger API文档
  GET  /redoc                        ReDoc API文档

█████████████████████████████████████████

📈 数据库表设计：

1. stock_history (股票历史行情)
   - ts_code (股票代码)
   - trade_date (交易日期)
   - open, high, low, close (OHLC)
   - volume, amount (成交量、成交额)
   - change_pct (涨跌幅)

2. stock_info (股票基础信息)
   - ts_code (股票代码)
   - symbol, name, area, industry
   - pe, pb (市盈率、市净率)
   - gross_margin, net_margin (毛利率、净利率)

3. stock_potential (潜力值评分)
   - ts_code, trade_date
   - potential_score (综合评分)
   - trend_score, momentum_score, volume_score, financial_score
   - predicted_change_pct, predicted_direction (预测数据)
   - recommendation (买卖建议)
   - confidence (置信度)

4. technical_indicators (技术指标)
   - ts_code, trade_date
   - ma5, ma10, ma20 (移动平均线)
   - rsi (RSI指标)
   - macd, macd_signal, macd_diff (MACD指标)
   - kdj_k, kdj_d, kdj_j (KDJ指标)
   - bb_upper, bb_mid, bb_lower (布林带)
   - volume_ma5, volume_ma20 (成交量指标)

█████████████████████████████████████████

🔧 技术栈：

后端:
  - Python 3.8+
  - FastAPI (Web框架)
  - SQLAlchemy (ORM)
  - Pandas & NumPy (数据处理)
  - AkShare (数据源)
  - Uvicorn (ASGI服务器)

前端:
  - HTML5
  - CSS3 (Flexbox/Grid)
  - JavaScript (ES6+)
  - ECharts 5.4 (可视化)
  - Fetch API (HTTP请求)

数据库:
  - SQLite (开发/测试)
  - PostgreSQL (生产可选)

可选扩展:
  - Redis (缓存)
  - TensorFlow (深度学习)
  - Scikit-learn (机器学习)

█████████████████████████████████████████

📋 快速开始命令：

# 安装依赖
cd backend
pip install -r requirements.txt

# 启动后端服务
cd ..
python run.py

# 启动前端服务 (新终端)
cd frontend
python -m http.server 3000

# 访问应用
http://localhost:3000          # 前端
http://localhost:8000/docs     # API文档

█████████████████████████████████████████

✨ 主要特性：

✓ 完整的技术指标计算库
✓ 智能潜力值评分算法
✓ 多模型趋势预测
✓ 自动化买卖建议生成
✓ 响应式Web界面
✓ RESTful API设计
✓ 实时数据支持
✓ 模拟数据模式（无需真实API）
✓ 详尽的代码注释
✓ 完整的项目文档

█████████████████████████████████████████
"""

print(project_structure)

# 生成快速统计
import os

def count_lines(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            return len(f.readlines())
    except:
        return 0

def analyze_directory(path):
    stats = {
        'python': 0,
        'javascript': 0,
        'css': 0,
        'html': 0,
        'markdown': 0
    }
    
    file_counts = {
        'python': 0,
        'javascript': 0,
        'css': 0,
        'html': 0,
        'markdown': 0
    }
    
    for root, dirs, files in os.walk(path):
        for file in files:
            filepath = os.path.join(root, file)
            lines = count_lines(filepath)
            
            if file.endswith('.py'):
                stats['python'] += lines
                file_counts['python'] += 1
            elif file.endswith('.js'):
                stats['javascript'] += lines
                file_counts['javascript'] += 1
            elif file.endswith('.css'):
                stats['css'] += lines
                file_counts['css'] += 1
            elif file.endswith('.html'):
                stats['html'] += lines
                file_counts['html'] += 1
            elif file.endswith('.md'):
                stats['markdown'] += lines
                file_counts['markdown'] += 1
    
    return stats, file_counts

base_path = '/home/kdq/Workspace/AI_Agent/AI_Coding/AI_Stocking'
if os.path.exists(base_path):
    stats, counts = analyze_directory(base_path)
    
    print("\n📊 代码行数统计：\n")
    print(f"  Python:     {stats['python']:>5} 行 ({counts['python']:>2} 个文件)")
    print(f"  JavaScript: {stats['javascript']:>5} 行 ({counts['javascript']:>2} 个文件)")
    print(f"  CSS:        {stats['css']:>5} 行 ({counts['css']:>2} 个文件)")
    print(f"  HTML:       {stats['html']:>5} 行 ({counts['html']:>2} 个文件)")
    print(f"  Markdown:   {stats['markdown']:>5} 行 ({counts['markdown']:>2} 个文件)")
    print(f"  ─────────────────────────")
    total = sum(stats.values())
    print(f"  总计:       {total:>5} 行")
