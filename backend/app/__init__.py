from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from config import config_by_name

db = SQLAlchemy()
jwt = JWTManager()

def create_app(config_name='development'):
    """Application factory."""
    app = Flask(__name__)
    app.config.from_object(config_by_name[config_name])
    
    # Initialize extensions
    db.init_app(app)
    jwt.init_app(app)
    CORS(app)
    
    # Register blueprints
    from app.routes.auth import auth_bp
    from app.routes.tasks import tasks_bp
    from app.routes.projects import projects_bp
    from app.routes.teams import teams_bp
    from app.routes.users import users_bp
    from app.routes.tags import tags_bp
    
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(tasks_bp, url_prefix='/api/tasks')
    app.register_blueprint(projects_bp, url_prefix='/api/projects')
    app.register_blueprint(teams_bp, url_prefix='/api/teams')
    app.register_blueprint(users_bp, url_prefix='/api/users')
    app.register_blueprint(tags_bp, url_prefix='/api/tags')
    
    # Create tables
    with app.app_context():
        db.create_all()
    
    return app
