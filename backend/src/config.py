import os
from dotenv import load_dotenv

# .env 파일 로드 (기존의 전문적인 환경 설정 유지)
env_path = os.path.join(os.path.dirname(__file__), '..', '.env')
load_dotenv(env_path)

class Config:
    """Flask 및 SQLAlchemy 설정"""
    
    # 1. Database 설정 (SQLAlchemy 전용으로 변경)
    # .env에 DATABASE_URL이 없으면 기본적으로 SQLite(app.db)를 사용합니다.
    SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URL', 'sqlite:///app.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # 2. Flask 기본 설정 (기존 설정 유지)
    FLASK_ENV = os.getenv('FLASK_ENV', 'development')
    DEBUG = os.getenv('DEBUG', 'False') == 'True'
    PORT = int(os.getenv('FLASK_PORT', 5000))
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key') # 보안을 위해 추가
    
    # 3. CORS 설정
    CORS_ORIGINS = os.getenv('CORS_ORIGINS', '*')