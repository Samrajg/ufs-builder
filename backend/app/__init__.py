import os
from flask import Flask
from flask_cors import CORS
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

from config import config_by_name

# --- Flask Application Factory ---

def create_app(config_name: str = 'development') -> Flask:
    """
    Creates and configures an instance of the Flask application.
    """
    app = Flask(__name__)

    # Load configuration from config.py
    app.config.from_object(config_by_name[config_name])

    # --- Initialize Extensions ---
    # Enable Cross-Origin Resource Sharing (CORS)
    CORS(app, origins=app.config['CORS_ORIGINS'])

    # Initialize Rate Limiter
    limiter = Limiter(
        app,
        key_func=get_remote_address,
        default_limits=app.config.get("RATELIMIT_DEFAULT", "200 per 5 minutes")
    )

    # --- Register Blueprints (API Routes) ---
    from .api.parse_routes import parse_bp
    from .api.command_routes import command_bp
    from .api.script_routes import script_bp # <-- Import the new blueprint
    # We will add more blueprints here as we create them
    # from .api import template_bp
    
    app.register_blueprint(parse_bp, url_prefix='/api')
    app.register_blueprint(command_bp, url_prefix='/api')
    app.register_blueprint(script_bp, url_prefix='/api') # <-- Register the new blueprint
    # app.register_blueprint(template_bp, url_prefix='/api')

    # A simple root route to check if the API is running
    @app.route('/')
    def index():
        return {"message": "UFS-Builder API is running!"}, 200

    return app