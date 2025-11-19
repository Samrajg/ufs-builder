import os
from app import create_app

# Determine the configuration from the environment variable, defaulting to 'development'
config_name = os.getenv('FLASK_CONFIG', 'development')

# Create the app instance using the factory
app = create_app(config_name)

if __name__ == '__main__':
    # For development, Flask's built-in server is sufficient.
    # In production, you would use a proper WSGI server like Gunicorn or uWSGI.
    app.run(
        host=os.environ.get('HOST', '127.0.0.1'),
        port=int(os.environ.get('PORT', 5000))
    )