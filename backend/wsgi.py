"""
WSGI入口点文件
用于生产环境部署Flask应用
"""
from app import create_app

app = create_app()

if __name__ == "__main__":
    app.run()
