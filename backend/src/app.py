"""Flask Application"""
import os
import importlib
from flask import Flask
from flask_cors import CORS
from .config import Config  # 상대 경로 임포트 확인
from .db import db          # SQLAlchemy 객체 임포트

def create_app():
    """Flask 앱 생성 및 초기화"""
    app = Flask(__name__)
    
    # 1. 설정 로드 (개별 설정 대신 객체 전체를 로드하는 것이 효율적입니다)
    app.config.from_object(Config)
    
    # 2. CORS 활성화
    CORS(app, origins=Config.CORS_ORIGINS)
    
    # 3. 데이터베이스 연결 및 초기화 (가장 중요한 수정 부분!)
    db.init_app(app)
    
    try:
        with app.app_context():
            # db.py에 정의된 클래스들을 바탕으로 실제 테이블(.db 파일) 생성
            db.create_all()
            print("✓ Database tables initialized successfully.")
    except Exception as e:
        print(f"✗ Error: Database initialization failed: {e}")
    
    # 4. 블루프린트 자동 탐지 및 등록 (기존 로직 유지)
    register_blueprints(app)
    
    return app

def register_blueprints(app):
    """modules 폴더에서 블루프린트를 자동으로 찾아 등록"""
    # 현재 파일 위치 기준으로 modules 경로 설정
    current_dir = os.path.dirname(__file__)
    modules_path = os.path.join(current_dir, 'modules')
    
    if not os.path.exists(modules_path):
        print(f"⚠ Warning: Modules directory not found at {modules_path}")
        return

    # modules 폴더 내의 모든 패키지 탐색
    for module_name in os.listdir(modules_path):
        module_path = os.path.join(modules_path, module_name)
        
        # 폴더이고 __init__.py가 있는지 확인
        if os.path.isdir(module_path) and os.path.exists(os.path.join(module_path, '__init__.py')):
            try:
                # 동적 임포트 (경로 주의: src 내부에 있으므로 src.modules... 일 수 있음)
                module = importlib.import_module(f'src.modules.{module_name}')
                
                bp_name = f'{module_name}_bp'
                if hasattr(module, bp_name):
                    blueprint = getattr(module, bp_name)
                    app.register_blueprint(blueprint, url_prefix=f'/api/{module_name}')
                    print(f"✓ Registered blueprint: {module_name} (URL: /api/{module_name})")
                else:
                    print(f"⚠ Blueprint '{bp_name}' not found in {module_name}")
            except Exception as e:
                print(f"✗ Error loading module '{module_name}': {e}")

if __name__ == '__main__':
    app = create_app()
    # Config에서 설정한 포트와 디버그 모드 사용
    app.run(host='0.0.0.0', port=getattr(Config, 'PORT', 5000), debug=getattr(Config, 'DEBUG', True))