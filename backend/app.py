from flask import Flask
from flask_cors import CORS
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

def create_app():
    app = Flask(__name__)
    
    # Load config
    app.config.from_object("config.Config")
    
    # Enable CORS so React frontend can talk to Flask
    CORS(app, origins=["http://localhost:5173"])
    
    # Register route blueprints
    from routes.calculate import bp as calculate_bp
    from routes.predict import bp as predict_bp
    from routes.recommend import bp as recommend_bp
    
    app.register_blueprint(calculate_bp)
    app.register_blueprint(predict_bp)
    app.register_blueprint(recommend_bp)
    
    # Simple health check route
    @app.route("/")
    def home():
        return {"message": "Rainwater Calculator API is running!"}
    
    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True, port=5000)