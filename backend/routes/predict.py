from flask import Blueprint, request, jsonify
from services.rainfall_api import get_city_coordinates
from ml.predict import (
    predict_monthly_rainfall,
    predict_next_months,
    get_rainfall_strategy
)
import os

bp = Blueprint("predict", __name__)


@bp.post("/api/predict")
def predict():
    """
    Predict future rainfall using ML model

    Request body:
    {
        "city" : "Mysuru",
        "year" : 2026       (optional)
    }
    """
    try:
        data = request.json

        if "city" not in data:
            return jsonify({
                "success": False,
                "error":   "Missing field: city"
            }), 400

        city = data["city"]
        year = data.get("year", None)

        # Get coordinates for the city
        location = get_city_coordinates(city)
        if not location:
            return jsonify({
                "success": False,
                "error":   f"City '{city}' not found"
            }), 404

        lat = location["latitude"]
        lon = location["longitude"]

        # Check if model exists
        model_path = os.path.join(
            os.path.dirname(os.path.dirname(__file__)),
            "ml", "models", "rainfall_model.pkl"
        )

        if not os.path.exists(model_path):
            return jsonify({
                "success": False,
                "error":   "ML model not trained yet. Run: python ml/train_model.py"
            }), 503

        # Get predictions
        monthly_predictions = predict_monthly_rainfall(
            city = city,
            lat  = lat,
            lon  = lon,
            year = year
        )

        # Get next 12 months forecast
        next_months = predict_next_months(
            city       = city,
            lat        = lat,
            lon        = lon,
            num_months = 12
        )

        # Get strategy
        strategy = get_rainfall_strategy(monthly_predictions)

        # Month names for response
        month_names = [
            "Jan", "Feb", "Mar", "Apr", "May", "Jun",
            "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
        ]

        return jsonify({
            "success":  True,
            "location": location,
            "predictions": {
                "yearly": [
                    {
                        "month":       month_names[i],
                        "rainfall_mm": monthly_predictions[i]
                    }
                    for i in range(12)
                ],
                "next_12_months": next_months,
                "strategy":       strategy
            }
        })

    except Exception as e:
        return jsonify({
            "success": False,
            "error":   str(e)
        }), 500


@bp.get("/api/predict/<city>")
def predict_by_city(city):
    """
    Quick GET endpoint to predict rainfall for a city
    Example: GET /api/predict/Mysuru
    """
    try:
        location = get_city_coordinates(city)
        if not location:
            return jsonify({
                "success": False,
                "error":   f"City '{city}' not found"
            }), 404

        monthly_predictions = predict_monthly_rainfall(
            city = city,
            lat  = location["latitude"],
            lon  = location["longitude"]
        )

        strategy   = get_rainfall_strategy(monthly_predictions)
        month_names = [
            "Jan", "Feb", "Mar", "Apr", "May", "Jun",
            "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
        ]

        return jsonify({
            "success":  True,
            "city":     city,
            "location": location,
            "monthly_rainfall_mm": [
                {"month": month_names[i], "rainfall_mm": monthly_predictions[i]}
                for i in range(12)
            ],
            "strategy": strategy
        })

    except Exception as e:
        return jsonify({
            "success": False,
            "error":   str(e)
        }), 500