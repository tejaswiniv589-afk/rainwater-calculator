from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os
from dotenv import load_dotenv

load_dotenv()

# Base class for all models
Base = declarative_base()

# Database URL from .env file
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///rainwater.db")

# Create engine
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}  # needed for SQLite
)

# Create session
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

def get_db():
    """Get database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_db():
    """Create all tables in database"""
    from database.models import RainfallData, CalculationHistory
    Base.metadata.create_all(bind=engine)
    print("✅ Database tables created successfully!")