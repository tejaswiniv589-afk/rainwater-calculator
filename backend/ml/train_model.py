import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pickle
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.preprocessing import LabelEncoder
from database.db import SessionLocal
from database.models import RainfallData

# Path to save the trained model
MODEL_PATH = os.path.join(os.path.dirname(__file__), "models", "rainfall_model.pkl")
ENCODER_PATH = os.path.join(os.path.dirname(__file__), "models", "city_encoder.pkl")


def load_data_from_db():
    """Load rainfall data from database"""
    print("📦 Loading data from database...")
    
    db = SessionLocal()
    try:
        records = db.query(RainfallData).all()
        
        if not records:
            print("❌ No data found in database!")
            print("   Please run: python database/seed_data.py first")
            return None
            
        data = [r.to_dict() for r in records]
        df = pd.DataFrame(data)
        print(f"✅ Loaded {len(df)} records from database")
        return df
        
    finally:
        db.close()


def prepare_features(df):
    """Prepare features for ML model"""
    print("\n🔧 Preparing features...")
    
    # Encode city names to numbers
    # ML models only understand numbers, not text
    le = LabelEncoder()
    df["city_encoded"] = le.fit_transform(df["city"])
    
    # Add season feature (helps model understand monsoon patterns)
    # 1=Winter, 2=Summer, 3=Monsoon, 4=Post-Monsoon
    def get_season(month):
        if month in [12, 1, 2]:
            return 1   # Winter
        elif month in [3, 4, 5]:
            return 2   # Summer
        elif month in [6, 7, 8, 9]:
            return 3   # Monsoon
        else:
            return 4   # Post-Monsoon

    df["season"] = df["month"].apply(get_season)
    
    # Features used to predict rainfall
    feature_columns = [
        "latitude",      # location
        "longitude",     # location
        "month",         # which month
        "year",          # which year
        "city_encoded",  # which city
        "season"         # which season
    ]
    
    X = df[feature_columns]
    y = df["rainfall_mm"]
    
    print(f"✅ Features ready — {len(X)} samples, {len(feature_columns)} features")
    return X, y, le


def train_model(X, y):
    """Train the Random Forest model"""
    print("\n🤖 Training Random Forest model...")
    
    # Split data — 80% training, 20% testing
    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=0.2,
        random_state=42
    )
    
    print(f"   Training samples : {len(X_train)}")
    print(f"   Testing samples  : {len(X_test)}")
    
    # Create and train the model
    model = RandomForestRegressor(
        n_estimators=100,    # 100 decision trees
        max_depth=10,        # max depth of each tree
        min_samples_split=5,
        random_state=42,
        n_jobs=-1            # use all CPU cores
    )
    
    model.fit(X_train, y_train)
    
    # Test the model accuracy
    y_pred = model.predict(X_test)
    mae = mean_absolute_error(y_test, y_pred)
    r2  = r2_score(y_test, y_pred)
    
    print(f"\n📊 Model Performance:")
    print(f"   R² Score : {r2:.3f}  (closer to 1.0 = better)")
    print(f"   MAE      : {mae:.2f} mm  (avg prediction error)")
    
    return model


def save_model(model, encoder):
    """Save trained model to disk"""
    print("\n💾 Saving model...")
    
    # Make sure models folder exists
    os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)
    
    # Save the model
    with open(MODEL_PATH, "wb") as f:
        pickle.dump(model, f)
    
    # Save the city encoder (needed for predictions later)
    with open(ENCODER_PATH, "wb") as f:
        pickle.dump(encoder, f)
    
    print(f"✅ Model saved to   : {MODEL_PATH}")
    print(f"✅ Encoder saved to : {ENCODER_PATH}")


def main():
    print("=" * 50)
    print("  RAINWATER ML MODEL TRAINING")
    print("=" * 50)
    
    # Step 1 — Load data
    df = load_data_from_db()
    if df is None:
        return
    
    # Step 2 — Prepare features
    X, y, encoder = prepare_features(df)
    
    # Step 3 — Train model
    model = train_model(X, y)
    
    # Step 4 — Save model
    save_model(model, encoder)
    
    print("\n🎉 Training complete! Model is ready to use.")
    print("=" * 50)


if __name__ == "__main__":
    main()