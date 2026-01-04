# 快速开始指南

## 📋 前置条件

- Python 3.8+
- pip 或 conda
- 现代浏览器 (Chrome, Firefox, Safari, Edge)

## 🚀 安装和运行

### 1. 克隆或下载项目

```bash
cd /home/kdq/Workspace/AI_Agent/AI_Coding/AI_Stocking
```

### 2. 安装后端依赖

```bash
cd backend
pip install -r requirements.txt
```

### 3. 配置环境变量

```bash
# 复制示例配置文件
cp ../.env.example ../.env

# 编辑 .env 文件（可选）
# 默认使用SQLite和模拟数据，无需额外配置
```

### 4. 启动后端服务

**方式一：使用启动脚本**
```bash
cd ..
python run.py
```

**方式二：直接使用uvicorn**
```bash
cd backend
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

服务启动成功后，你会看到：
```
Uvicorn running on http://0.0.0.0:8000
```

### 5. 启动前端服务

**方式一：使用Python简易服务器**
```bash
cd frontend
python -m http.server 3000
```

**方式二：使用Node.js http-server**
```bash
cd frontend
npx http-server -p 3000
```

**方式三：使用Nginx/Apache**
```bash
# 将frontend目录配置为web根目录
```

### 6. 访问应用

打开浏览器访问：
- **前端应用**: http://localhost:3000
- **API文档**: http://localhost:8000/docs (Swagger UI)
- **API健康检查**: http://localhost:8000/health

## 📊 使用示例

### 1. 查看API文档

访问 http://localhost:8000/docs，可以看到所有可用的API端点和参数说明。

### 2. 获取股票列表

```bash
curl http://localhost:8000/api/stocks/list?limit=10
```

响应示例：
```json
{
  "status": "success",
  "data": [
    {
      "ts_code": "600000",
      "name": "浦发银行",
      "price": 10.5,
      "change_pct": 1.2
    }
  ],
  "total": 5,
  "skip": 0,
  "limit": 10
}
```

### 3. 获取股票潜力值

```bash
curl http://localhost:8000/api/analysis/600000/potential?days=100
```

响应示例：
```json
{
  "status": "success",
  "ts_code": "600000",
  "potential_score": 72.5,
  "scores": {
    "potential_score": 72.5,
    "trend_score": 75,
    "momentum_score": 70,
    "volume_score": 68,
    "financial_score": 75
  }
}
```

### 4. 获取买卖建议

```bash
curl http://localhost:8000/api/analysis/600000/recommendation?days=100
```

响应示例：
```json
{
  "status": "success",
  "ts_code": "600000",
  "potential_score": 72.5,
  "predicted_change_pct": 1.8,
  "predicted_direction": "上升",
  "confidence": 0.65,
  "recommendation": "买入",
  "detail": {
    "trend_score": 75,
    "momentum_score": 70,
    "volume_score": 68,
    "financial_score": 75
  }
}
```

## 🔧 配置说明

### 使用真实数据源

编辑 `.env` 文件：

```env
USE_MOCK_DATA=false
```

确保已安装akshare包：
```bash
pip install akshare
```

### 使用PostgreSQL数据库

```env
DATABASE_URL=postgresql://user:password@localhost:5432/ai_stocking
```

### 启用Redis缓存

```env
REDIS_URL=redis://localhost:6379/0
CACHE_TTL=3600
```

## 📁 项目结构说明

```
AI_Stocking/
├── backend/                    # 后端服务
│   ├── app/
│   │   ├── main.py            # FastAPI应用入口
│   │   ├── core/              # 核心业务逻辑
│   │   │   ├── indicators.py  # 技术指标计算
│   │   │   ├── potential.py   # 潜力值评分
│   │   │   └── prediction.py  # 趋势预测
│   │   ├── data/              # 数据层
│   │   │   ├── database.py    # 数据库配置
│   │   │   ├── models.py      # 数据模型
│   │   │   └── datasource.py  # 数据源接口
│   │   └── api/               # API路由
│   │       ├── stocks.py      # 股票信息API
│   │       └── analysis.py    # 分析数据API
│   ├── requirements.txt       # Python依赖
│   └── config.py             # 配置文件
├── frontend/                  # 前端应用
│   ├── index.html            # 主页
│   ├── css/
│   │   └── style.css         # 样式表
│   └── js/
│       ├── main.js           # 主逻辑
│       └── charts.js         # ECharts配置
├── docs/                      # 文档
│   └── ARCHITECTURE.md        # 架构文档
├── .env.example              # 环境配置示例
├── run.py                    # 启动脚本
└── README.md                 # 项目说明
```

## 🐛 常见问题

### Q: 后端服务无法启动

**A:** 检查以下几点：
1. Python版本 >= 3.8
2. 依赖包安装完整：`pip install -r requirements.txt`
3. 检查8000端口是否被占用
4. 查看错误日志

### Q: 前端无法访问API

**A:** 
1. 确保后端服务已启动
2. 检查CORS配置是否正确
3. 浏览器控制台查看具体错误信息
4. 尝试直接访问 http://localhost:8000/health

### Q: 股票数据显示为空

**A:**
1. 检查是否在使用模拟数据（USE_MOCK_DATA=true）
2. 如使用真实数据，确认网络连接
3. 检查akshare包版本是否最新

### Q: 潜力值计算有问题

**A:**
1. 检查历史数据是否足够（至少50条）
2. 查看后端日志中的错误信息
3. 手动调用API测试数据接口

## 📈 下一步

1. **实现实时推送** - 使用WebSocket推送实时数据
2. **优化预测模型** - 引入LSTM等深度学习算法
3. **数据可视化增强** - 添加更多图表类型
4. **用户认证系统** - 添加登录和个人配置
5. **量化策略** - 构建自动交易策略引擎

## 📞 支持

有问题？
1. 查看API文档: http://localhost:8000/docs
2. 查看架构文档: docs/ARCHITECTURE.md
3. 检查后端日志输出

## 📄 许可证

MIT License

## ⚠️ 免责声明

本项目仅供学习和研究使用，**不构成任何投资建议**。
使用者需自行承担投资风险，与开发者无关。
