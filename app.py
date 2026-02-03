from flask import Flask
from flask_cors import CORS
from config import Config
from models.database import db

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # Initialize extensions
    db.init_app(app)
    CORS(app)
    
    # Register blueprints
    from routes.dashboard import dashboard_bp
    from routes.diagnostics import diagnostics_bp
    from routes.chat import chat_bp
    
    app.register_blueprint(dashboard_bp, url_prefix='/api')
    app.register_blueprint(diagnostics_bp, url_prefix='/api')
    app.register_blueprint(chat_bp, url_prefix='/api')
    
    # Create tables
    with app.app_context():
        try:
            # Import models to ensure they are registered
            from models.plots import Plot
            from models.crops import Crop
            from models.chat import ChatMessage
            
            db.create_all()
        except Exception as e:
            print(f"Database initialization error: {e}")
    
    @app.route('/')
    def health_check():
        return {"status": "healthy", "service": "LRX Harvest Backend"}
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=5000)