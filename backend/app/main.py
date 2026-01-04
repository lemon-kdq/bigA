"""
FastAPI 应用主入口
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import os
from app.api import stocks, analysis
from app.data.database import init_db

# 初始化 FastAPI 应用
app = FastAPI(
    title="A股潜力股分析平台",
    description="基于技术指标和机器学习的股票潜力评分系统",
    version="1.0.0"
)

# CORS 配置（允许前端跨域请求）
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 初始化数据库
@app.on_event("startup")
async def startup_event():
    """应用启动时初始化数据库"""
    await init_db()
    print("✅ 数据库初始化完成")

# 注册路由
app.include_router(stocks.router, prefix="/api/stocks", tags=["stocks"])
app.include_router(analysis.router, prefix="/api/analysis", tags=["analysis"])

# 挂载静态文件（前端）
frontend_dir = os.path.join(os.path.dirname(__file__), "../../frontend")
if os.path.exists(frontend_dir):
    app.mount("/", StaticFiles(directory=frontend_dir, html=True), name="frontend")

@app.get("/")
async def root():
    """根路由"""
    return {
        "message": "欢迎使用A股潜力股分析平台",
        "api_docs": "/docs",
        "api_version": "1.0.0"
    }

@app.get("/health")
async def health():
    """健康检查"""
    return {
        "status": "healthy",
        "message": "服务运行正常"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
