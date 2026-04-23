from flask import Blueprint, request, jsonify
from services.calculator import run_full_calculation
from services.rainfall_api import get_complete_rainfall_data
from database.db import SessionLocal
from database.models import CalculationHistory

bp = Blueprint("calculate", __name__)


@bp.post("/api/calculate")
def calculate():
    """
    Main calculation endpoint
    
    Request body:
    {
        "city"        : "Mysuru",
        "roof_area_m2": 100,
        "members"     : 4,
        "tank_cost"   : 25000
    }
    """
    try:
        data = request.json

        # Validate required fields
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
        tank_cost    = float(data.get("tank_cost", 25000))

        # Validate values
        if roof_area <= 0:
            return jsonify({
                "success": False,
                "error":   "Roof area must be greater than 0"
            }), 400

        if members <= 0:
            return jsonify({
                "success": False,
                "error":   "Members must be at least 1"
            }), 400

        # Step 1 — Get rainfall data for city
        rainfall_data = get_complete_rainfall_data(city)
        if not rainfall_data["success"]:
            return jsonify({
                "success": False,
                "error":   rainfall_data["error"]
            }), 404

        monthly_rainfall = rainfall_data["historical_monthly_avg_mm"]
        location         = rainfall_data["location"]

        # Step 2 — Run calculations
        result = run_full_calculation(
            roof_area_m2        = roof_area,
            monthly_rainfall_mm = monthly_rainfall,
            members             = members,
            tank_cost           = tank_cost
        )

        # Step 3 — Save to history
        db = SessionLocal()
        try:
            history = CalculationHistory(
                city                     = city,
                roof_area_m2             = roof_area,
                members                  = members,
                annual_collection_litres = result["summary"]["annual_collection_litres"],
                tank_size_litres         = result["summary"]["recommended_tank_litres"],
                annual_savings_inr       = result["summary"]["annual_savings_inr"],
                payback_years            = result["summary"]["roi"]["payback_years"]
            )
            db.add(history)
            db.commit()
        finally:
            db.close()

        # Step 4 — Return response
        return jsonify({
            "success":  True,
            "location": location,
            "result":   result
        })

    except Exception as e:
        return jsonify({
            "success": False,
            "error":   str(e)
        }), 500


@bp.get("/api/history")
def get_history():
    """Get last 10 calculations"""
    db = SessionLocal()
    try:
        records = (
            db.query(CalculationHistory)
            .order_by(CalculationHistory.created_at.desc())
            .limit(10)
            .all()
        )
        return jsonify({
            "success": True,
            "history": [r.to_dict() for r in records]
        })
    finally:
        db.close()