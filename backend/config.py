"""
配置文件
"""
import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

# 数据库配置
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "sqlite:///./ai_stocking.db"
)

# API配置
API_HOST = os.getenv("API_HOST", "0.0.0.0")
API_PORT = int(os.getenv("API_PORT", 8000))
API_RELOAD = os.getenv("API_RELOAD", "true").lower() == "true"

# 数据源配置
USE_MOCK_DATA = os.getenv("USE_MOCK_DATA", "true").lower() == "true"

# AkShare 配置（如果使用真实数据）
AKSHARE_TIMEOUT = int(os.getenv("AKSHARE_TIMEOUT", 30))

# 日志配置
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

# CORS 配置
CORS_ORIGINS = os.getenv("CORS_ORIGINS", "*").split(",")

# 缓存配置（可选）
REDIS_URL = os.getenv("REDIS_URL", None)
CACHE_TTL = int(os.getenv("CACHE_TTL", 3600))  # 1小时

# 应用信息
APP_NAME = "A股潜力股分析平台"
APP_VERSION = "1.0.0"
APP_DESCRIPTION = "基于技术指标和机器学习的股票潜力评分系统"
