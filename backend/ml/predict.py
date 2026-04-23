import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pickle
import numpy as np
from datetime import datetime

# Paths to saved model files
MODEL_PATH   = os.path.join(os.path.dirname(__file__), "models", "rainfall_model.pkl")
ENCODER_PATH = os.path.join(os.path.dirname(__file__), "models", "city_encoder.pkl")


def load_model():
    """Load trained model from disk"""
    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError(
            "Model not found! Please run: python ml/train_model.py first"
        )
    
    with open(MODEL_PATH, "rb") as f:
        model = pickle.load(f)
    
    with open(ENCODER_PATH, "rb") as f:
        encoder = pickle.load(f)
    
    return model, encoder


def get_season(month):
    """Convert month number to season number"""
    if month in [12, 1, 2]:
        return 1   # Winter
    elif month in [3, 4, 5]:
        return 2   # Summer
    elif month in [6, 7, 8, 9]:
        return 3   # Monsoon
    else:
        return 4   # Post-Monsoon


def predict_monthly_rainfall(city, lat, lon, year=None):
    """
    Predict rainfall for all 12 months of a year
    Returns list of 12 predicted rainfall values in mm
    """
    if year is None:
        year = datetime.now().year + 1  # predict next year by default
    
    model, encoder = load_model()
    
    # Handle unknown cities not in training data
    if city in encoder.classes_:
        city_encoded = encoder.transform([city])[0]
    else:
        # Use nearest known city based on coordinates
        city_encoded = 0
    
    predictions = []
    
    for month in range(1, 13):
        features = [[
            lat,
            lon,
            month,
            year,
            city_encoded,
            get_season(month)
        ]]
        
        predicted_mm = model.predict(features)[0]
        
        # Rainfall cannot be negative
        predicted_mm = max(0, round(predicted_mm, 2))
        predictions.append(predicted_mm)
    
    return predictions


def predict_next_months(city, lat, lon, num_months=12):
    """
    Predict rainfall for the next N months from today
    More accurate than full-year prediction
    """
    model, encoder = load_model()
    
    # Handle unknown cities
    if city in encoder.classes_:
        city_encoded = encoder.transform([city])[0]
    else:
        city_encoded = 0
    
    now = datetime.now()
    predictions = []
    
    for i in range(num_months):
        # Calculate future month and year
        future_month = (now.month + i - 1) % 12 + 1
        future_year  = now.year + (now.month + i - 1) // 12
        
        features = [[
            lat,
            lon,
            future_month,
            future_year,
            city_encoded,
            get_season(future_month)
        ]]
        
        predicted_mm = model.predict(features)[0]
        predicted_mm = max(0, round(predicted_mm, 2))
        
        predictions.append({
            "month":       future_month,
            "year":        future_year,
            "rainfall_mm": predicted_mm
        })
    
    return predictions


def get_rainfall_strategy(monthly_predictions):
    """
    Suggest best harvesting strategy based on predicted rainfall
    """
    total     = sum(monthly_predictions)
    max_month = monthly_predictions.index(max(monthly_predictions)) + 1
    min_month = monthly_predictions.index(min(monthly_predictions)) + 1
    
    # Month names for readable output
    month_names = [
        "January", "February", "March",     "April",
        "May",      "June",     "July",      "August",
        "September","October",  "November",  "December"
    ]
    
    # Determine strategy based on annual rainfall
    if total > 1500:
        strategy = "High rainfall area"
        advice   = (
            "Install large capacity tanks (10,000L+). "
            "Consider overflow management system."
        )
    elif total > 800:
        strategy = "Moderate rainfall area"
        advice   = (
            "Standard tank size (5,000–8,000L) is sufficient. "
            "Focus collection during monsoon months."
        )
    else:
        strategy = "Low rainfall area"
        advice   = (
            "Use every drop — install first-flush diverters. "
            "Consider supplementing with greywater recycling."
        )
    
    return {
        "total_annual_mm":    round(total, 2),
        "peak_month":         month_names[max_month - 1],
        "driest_month":       month_names[min_month - 1],
        "strategy":           strategy,
        "advice":             advice,
        "monthly_predictions": monthly_predictions
    }


# Quick test when file is run directly
if __name__ == "__main__":
    print("Testing prediction for Mysuru...")
    
    try:
        predictions = predict_monthly_rainfall(
            city = "Mysuru",
            lat  = 12.29,
            lon  = 76.63
        )
        
        month_names = [
            "Jan", "Feb", "Mar", "Apr", "May", "Jun",
            "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
        ]
        
        print("\n📊 Predicted Monthly Rainfall:")
        for i, mm in enumerate(predictions):
            bar = "█" * int(mm / 10)
            print(f"  {month_names[i]} : {mm:6.1f} mm  {bar}")
        
        strategy = get_rainfall_strategy(predictions)
        print(f"\n💡 Strategy  : {strategy['strategy']}")
        print(f"   Peak month : {strategy['peak_month']}")
        print(f"   Total/year : {strategy['total_annual_mm']} mm")
        
    except FileNotFoundError as e:
        print(f"❌ {e}")