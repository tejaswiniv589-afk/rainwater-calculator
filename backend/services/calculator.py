import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import Config


def calculate_monthly_collection(roof_area_m2, monthly_rainfall_mm):
    """
    Calculate how much rainwater can be collected each month
    
    Formula:
    Collection (litres) = Roof Area (m²) × Rainfall (m) × Runoff Coefficient × 1000
    
    Example:
    100m² roof × 100mm rain × 0.85 runoff × 1000 = 8,500 litres
    """
    monthly_collection = []
    
    for rainfall_mm in monthly_rainfall_mm:
        # Convert mm to metres (divide by 1000)
        rainfall_m = rainfall_mm / 1000
        
        # Calculate collection in litres
        litres = roof_area_m2 * rainfall_m * Config.RUNOFF_COEFFICIENT * 1000
        monthly_collection.append(round(litres, 2))
    
    return monthly_collection


def calculate_annual_collection(monthly_collection):
    """Sum up all 12 months to get yearly total"""
    return round(sum(monthly_collection), 2)


def recommend_tank_size(annual_litres, members=4):
    """
    Recommend optimal tank size based on:
    - Annual water collected
    - Number of household members
    - Buffer days needed
    
    Returns tank size in litres
    """
    # Daily water need for the household
    daily_need = Config.DAILY_USAGE_PER_PERSON * members
    
    # Tank should cover buffer days of usage
    buffer_capacity = daily_need * Config.TANK_BUFFER_DAYS
    
    # Tank should not be larger than what you can collect
    max_useful_size = annual_litres * 0.4  # 40% of annual collection
    
    # Recommended size is the smaller of both
    recommended = min(buffer_capacity, max_useful_size)
    
    # Round up to nearest 500 litres (standard tank sizes)
    recommended = round(recommended / 500) * 500
    
    # Minimum tank size is 1000 litres
    recommended = max(1000, recommended)
    
    return int(recommended)


def calculate_water_savings(annual_litres, water_cost_per_litre=None):
    """
    Calculate how much money saved per year
    by using harvested rainwater
    """
    if water_cost_per_litre is None:
        water_cost_per_litre = Config.WATER_COST_PER_LITRE
    
    annual_savings = annual_litres * water_cost_per_litre
    return round(annual_savings, 2)


def calculate_roi(tank_cost, annual_savings_inr, maintenance_cost=None):
    """
    Calculate Return on Investment (ROI)
    
    Payback period = Tank Cost / Net Annual Savings
    
    Example:
    Tank costs ₹25,000
    Saves ₹3,000/year
    Maintenance ₹2,000/year
    Net savings = ₹1,000/year
    Payback = 25 years
    """
    if maintenance_cost is None:
        maintenance_cost = Config.DEFAULT_MAINTENANCE_COST
    
    # Net savings after maintenance
    net_annual_savings = annual_savings_inr - maintenance_cost
    
    if net_annual_savings <= 0:
        return {
            "payback_years":        None,
            "net_annual_savings":   round(net_annual_savings, 2),
            "total_savings_10yr":   round(annual_savings_inr * 10, 2),
            "roi_percentage":       0,
            "message":              "Maintenance cost exceeds savings. Consider cheaper tank options."
        }
    
    # Years to recover the investment
    payback_years = tank_cost / net_annual_savings
    
    # Total savings over 10 years minus tank cost
    total_savings_10yr = (net_annual_savings * 10) - tank_cost
    
    # ROI percentage
    roi_percentage = (net_annual_savings / tank_cost) * 100
    
    return {
        "payback_years":      round(payback_years, 1),
        "net_annual_savings": round(net_annual_savings, 2),
        "total_savings_10yr": round(total_savings_10yr, 2),
        "roi_percentage":     round(roi_percentage, 2),
        "message":            f"You will recover your investment in {round(payback_years, 1)} years"
    }


def run_full_calculation(roof_area_m2, monthly_rainfall_mm, members, tank_cost):
    """
    Run complete calculation — called by the API route
    Returns everything needed for the dashboard
    """
    # Step 1 — Monthly collection
    monthly_collection = calculate_monthly_collection(
        roof_area_m2, 
        monthly_rainfall_mm
    )
    
    # Step 2 — Annual total
    annual_collection = calculate_annual_collection(monthly_collection)
    
    # Step 3 — Tank size
    tank_size = recommend_tank_size(annual_collection, members)
    
    # Step 4 — Savings
    annual_savings = calculate_water_savings(annual_collection)
    
    # Step 5 — ROI
    roi = calculate_roi(tank_cost, annual_savings)
    
    # Month names for frontend chart
    month_names = [
        "Jan", "Feb", "Mar", "Apr", "May", "Jun",
        "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
    ]
    
    return {
        "monthly_data": [
            {
                "month":          month_names[i],
                "rainfall_mm":    round(monthly_rainfall_mm[i], 2),
                "collection_litres": monthly_collection[i]
            }
            for i in range(12)
        ],
        "summary": {
            "annual_collection_litres": annual_collection,
            "recommended_tank_litres":  tank_size,
            "annual_savings_inr":       annual_savings,
            "roi":                      roi
        }
    }


# Quick test
if __name__ == "__main__":
    # Test with sample data
    test_rainfall = [10, 5, 15, 30, 60, 120, 150, 140, 100, 60, 20, 10]
    
    result = run_full_calculation(
        roof_area_m2       = 100,
        monthly_rainfall_mm = test_rainfall,
        members            = 4,
        tank_cost          = 25000
    )
    
    print("📊 Monthly Collection:")
    for month in result["monthly_data"]:
        print(f"  {month['month']} : {month['collection_litres']} litres")
    
    print(f"\n💧 Annual Collection : {result['summary']['annual_collection_litres']} litres")
    print(f"🪣 Tank Size         : {result['summary']['recommended_tank_litres']} litres")
    print(f"💰 Annual Savings    : ₹{result['summary']['annual_savings_inr']}")
    print(f"📈 Payback Period    : {result['summary']['roi']['payback_years']} years")