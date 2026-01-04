#!/usr/bin/env python
"""
启动脚本
"""
import os
import sys

# 添加后端目录到Python路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(
        'app.main:app',
        host='0.0.0.0',
        port=8000,
        reload=True,
        log_level='info'
    )
