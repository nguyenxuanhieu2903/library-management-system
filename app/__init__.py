from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager
from dotenv import load_dotenv
import os

db = SQLAlchemy()
migrate = Migrate()
login_manager = LoginManager()

def create_app():
    load_dotenv()
    
    app = Flask(__name__)
    
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY')
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    
    # Tạm comment — sẽ mở lại khi viết routes xong
    # from app.routes.auth import auth_bp
    # from app.routes.books import books_bp
    # from app.routes.loans import loans_bp
    # from app.routes.admin import admin_bp
    
    # app.register_blueprint(auth_bp)
    # app.register_blueprint(books_bp)
    # app.register_blueprint(loans_bp)
    # app.register_blueprint(admin_bp)

    @app.route('/')
    def index():
        return '<h1>Library Management System đang chạy! 🚀</h1>'
    
    return app