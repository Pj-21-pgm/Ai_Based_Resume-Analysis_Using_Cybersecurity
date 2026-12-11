import logging
from flask import Flask
from flask_cors import CORS
from .config import Config
from .db import init_db
from .api.routes import api_bp

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)

def create_app() -> Flask:
    app = Flask(__name__)
    app.config["MAX_CONTENT_LENGTH"] = Config.MAX_CONTENT_LENGTH
    
    # Enable CORS for local Vite dev server and general clients
    CORS(app, resources={r"/api/*": {"origins": "*"}})
    
    # Initialize SQLite database schema
    init_db()
    
    # Register blueprints
    app.register_blueprint(api_bp)
    
    return app
