from flask import Flask
from .extensions import db, migrate, login_manager, csrf, mail
from .config import Config

def create_app(class_config = Config):
    app = Flask(__name__)
    
    db.init_app(app)
    migrate.init_app(app)
    login_manager.init_app(app)
    csrf.init_app(app)
    mail.init_app(app)
    
    return app
    
    