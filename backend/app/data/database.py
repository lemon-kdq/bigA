"""
数据库连接和操作
"""
import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from app.data.models import Base

# 数据库配置
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./stock_data.db")

# 创建数据库引擎
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False} if "sqlite" in DATABASE_URL else {},
    echo=False
)

# 创建会话工厂
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

async def init_db():
    """初始化数据库表"""
    Base.metadata.create_all(bind=engine)
    print("✅ 所有数据库表创建完成")

def get_db() -> Session:
    """获取数据库会话（依赖注入）"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_db_session() -> Session:
    """直接获取数据库会话"""
    return SessionLocal()

def close_db(db: Session):
    """关闭数据库会话"""
    if db:
        db.close()
