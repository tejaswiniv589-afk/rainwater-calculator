def get_harvesting_strategy(
    annual_rainfall_mm,
    annual_collection_litres,
    roof_area_m2,
    members,
    tank_size_litres
):
    """
    Suggest the best rainwater harvesting strategy
    based on location and household data
    """
    
    # Determine rainfall zone
    if annual_rainfall_mm >= 2000:
        zone = "Very High Rainfall"
    elif annual_rainfall_mm >= 1200:
        zone = "High Rainfall"
    elif annual_rainfall_mm >= 600:
        zone = "Moderate Rainfall"
    elif annual_rainfall_mm >= 300:
        zone = "Low Rainfall"
    else:
        zone = "Very Low Rainfall"
    
    # Build recommendations list
    recommendations = []
    
    # Tank recommendation
    if tank_size_litres >= 10000:
        recommendations.append({
            "type":        "Tank",
            "priority":    "High",
            "suggestion":  "Install an underground sump tank (10,000L+) for maximum storage",
            "cost_range":  "₹40,000 – ₹80,000"
        })
    elif tank_size_litres >= 5000:
        recommendations.append({
            "type":        "Tank",
            "priority":    "High",
            "suggestion":  "Install an above-ground polyethylene tank (5,000–8,000L)",
            "cost_range":  "₹15,000 – ₹35,000"
        })
    else:
        recommendations.append({
            "type":        "Tank",
            "priority":    "Medium",
            "suggestion":  "A small rooftop tank (1,000–3,000L) is sufficient",
            "cost_range":  "₹5,000 – ₹15,000"
        })
    
    # Filter recommendation
    recommendations.append({
        "type":       "Filter",
        "priority":   "High",
        "suggestion": "Install a first-flush diverter to remove initial dirty water",
        "cost_range": "₹500 – ₹2,000"
    })
    
    # Roof recommendation
    if roof_area_m2 < 50:
        recommendations.append({
            "type":       "Roof",
            "priority":   "Medium",
            "suggestion": "Small roof area — use metal or RCC roof for better runoff",
            "cost_range": "Depends on material"
        })
    else:
        recommendations.append({
            "type":       "Roof",
            "priority":   "Low",
            "suggestion": "Good roof area — ensure gutters are clean before monsoon",
            "cost_range": "₹0 – ₹1,000"
        })
    
    # Low rainfall special advice
    if annual_rainfall_mm < 500:
        recommendations.append({
            "type":       "Supplement",
            "priority":   "High",
            "suggestion": "Low rainfall area — consider greywater recycling alongside harvesting",
            "cost_range": "₹10,000 – ₹25,000"
        })
    
    # Members based advice
    daily_need    = members * 150
    daily_harvest = annual_collection_litres / 365
    coverage_pct  = min(100, round((daily_harvest / daily_need) * 100, 1))
    
    return {
        "rainfall_zone":       zone,
        "annual_rainfall_mm":  round(annual_rainfall_mm, 2),
        "coverage_percentage": coverage_pct,
        "message": (
            f"Rainwater can cover {coverage_pct}% of your "
            f"household's daily water needs"
        ),
        "recommendations": recommendations
    }


# Quick test
if __name__ == "__main__":
    result = get_harvesting_strategy(
        annual_rainfall_mm       = 850,
        annual_collection_litres = 72250,
        roof_area_m2             = 100,
        members                  = 4,
        tank_size_litres         = 9000
    )
    
    print(f"🌍 Zone     : {result['rainfall_zone']}")
    print(f"💧 Coverage : {result['coverage_percentage']}%")
    print(f"💬 Message  : {result['message']}")
    print(f"\n📋 Recommendations:")
    for r in result["recommendations"]:
        print(f"  [{r['priority']}] {r['type']} — {r['suggestion']}")
        print(f"         Cost: {r['cost_range']}")