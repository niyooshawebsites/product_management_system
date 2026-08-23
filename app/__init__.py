from flask import Flask
from .extensions import db, migrate, login_manager, csrf, mail
from .config import Config
from .auth.routes import auth_bp
from .main.routes import main_bp

def create_app(config_class = Config):
    app = Flask(__name__)
    
    # load the configurations
    app.config.from_object(config_class)
    
    # initialize the extensions
    db.init_app(app)
    migrate.init_app(app)
    login_manager.init_app(app)
    csrf.init_app(app)
    mail.init_app(app)
    
    # register the bluebprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)
    
    return app
    
    