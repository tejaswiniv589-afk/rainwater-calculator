from flask import Blueprint, request, jsonify
from services.recommender import get_harvesting_strategy
from services.rainfall_api import get_complete_rainfall_data

bp = Blueprint("recommend", __name__)


@bp.post("/api/recommend")
def recommend():
    """
    Get harvesting strategy recommendation

    Request body:
    {
        "city"         : "Mysuru",
        "roof_area_m2" : 100,
        "members"      : 4,
        "tank_size"    : 9000
    }
    """
    try:
        data = request.json

        # Validate fields
        required = ["city", "roof_area_m2", "members"]
        for field in required:
            if field not in data:
                return jsonify({
                    "success": False,
                    "error":   f"Missing field: {field}"
                }), 400

        city         = data["city"]
        roof_area    = float(data["roof_area_m2"])
        members      = int(data["members"])
        tank_size    = int(data.get("tank_size", 5000))

        # Get rainfall data
        rainfall_data = get_complete_rainfall_data(city)
        if not rainfall_data["success"]:
            return jsonify({
                "success": False,
                "error":   rainfall_data["error"]
            }), 404

        monthly_rainfall     = rainfall_data["historical_monthly_avg_mm"]
        annual_rainfall_mm   = sum(monthly_rainfall)

        # Calculate annual collection
        annual_collection = (
            roof_area *
            (annual_rainfall_mm / 1000) *
            0.85 *
            1000
        )

        # Get strategy
        strategy = get_harvesting_strategy(
            annual_rainfall_mm       = annual_rainfall_mm,
            annual_collection_litres = annual_collection,
            roof_area_m2             = roof_area,
            members                  = members,
            tank_size_litres         = tank_size
        )

        return jsonify({
            "success":  True,
            "city":     city,
            "strategy": strategy
        })

    except Exception as e:
        return jsonify({
            "success": False,
            "error":   str(e)
        }), 500


@bp.get("/api/cities")
def get_cities():
    """
    Return list of supported Indian cities
    Frontend uses this to show suggestions
    """
    cities = [
        {"city": "Mysuru",     "lat": 12.29, "lon": 76.63, "state": "Karnataka"},
        {"city": "Bengaluru",  "lat": 12.97, "lon": 77.59, "state": "Karnataka"},
        {"city": "Mumbai",     "lat": 19.07, "lon": 72.87, "state": "Maharashtra"},
        {"city": "Chennai",    "lat": 13.08, "lon": 80.27, "state": "Tamil Nadu"},
        {"city": "Delhi",      "lat": 28.61, "lon": 77.20, "state": "Delhi"},
        {"city": "Hyderabad",  "lat": 17.38, "lon": 78.48, "state": "Telangana"},
        {"city": "Kolkata",    "lat": 22.57, "lon": 88.36, "state": "West Bengal"},
        {"city": "Pune",       "lat": 18.52, "lon": 73.85, "state": "Maharashtra"},
        {"city": "Jaipur",     "lat": 26.91, "lon": 75.78, "state": "Rajasthan"},
        {"city": "Ahmedabad",  "lat": 23.02, "lon": 72.57, "state": "Gujarat"},
    ]
    return jsonify({
        "success": True,
        "cities":  cities
    })