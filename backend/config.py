import os

class Config:
    # Flask secret key (used for sessions/security)
    SECRET_KEY = os.getenv("SECRET_KEY", "rainwater-secret-key-2024")
    
    # Database — SQLite for local, PostgreSQL for production
    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL", 
        "sqlite:///rainwater.db"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Open-Meteo API base URLs (no API key needed)
    RAINFALL_API_URL = "https://archive-api.open-meteo.com/v1/archive"
    GEOCODING_API_URL = "https://geocoding-api.open-meteo.com/v1/search"
    FORECAST_API_URL = "https://api.open-meteo.com/v1/forecast"
    
    # Rainwater calculation constants
    RUNOFF_COEFFICIENT = 0.85       # 85% of rain is collectible
    DAILY_USAGE_PER_PERSON = 150    # litres per person per day
    TANK_BUFFER_DAYS = 15           # tank covers 30 days of usage
    WATER_COST_PER_LITRE = 0.03    # ₹30 per 1000 litres
    DEFAULT_MAINTENANCE_COST = 2000 # ₹2000 per year
    DEFAULT_TANK_COST = 25000       # ₹25000 default tank price
    
    # ML model path
    MODEL_PATH = os.path.join(
        os.path.dirname(__file__), 
        "ml", "models", "rainfall_model.pkl"
    )


class DevelopmentConfig(Config):
    DEBUG = True


class ProductionConfig(Config):
    DEBUG = False