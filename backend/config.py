import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    """Base configuration."""
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'a-default-secret-key-change-me'
    STATIC_FOLDER = 'static'
    TEMPLATES_FOLDER = 'templates'
    # Rate limiting: 200 requests per 5 minutes per IP
    RATELIMIT_STORAGE_URL = "memory://"
    RATELIMIT_DEFAULT = "200 per 5 minutes"

class DevelopmentConfig(Config):
    """Development configuration."""
    FLASK_ENV = 'development'
    DEBUG = True
    CORS_ORIGINS = [os.environ.get('FRONTEND_URL') or "http://localhost:8080"]

class ProductionConfig(Config):
    """Production configuration."""
    FLASK_ENV = 'production'
    DEBUG = False
    # In production, you would set a proper list of allowed origins
    CORS_ORIGINS = ["https://yourdomain.com"]

class TestingConfig(Config):
    """Testing configuration."""
    TESTING = True
    WTF_CSRF_ENABLED = False
    CORS_ORIGINS = "*"

# Dictionary to easily access configurations by name
config_by_name = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig
}