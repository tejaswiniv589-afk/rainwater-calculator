import requests
import pandas as pd
from datetime import datetime


def get_city_coordinates(city_name):
    """
    Convert city name to latitude/longitude
    using Open-Meteo free geocoding API
    """
    url = "https://geocoding-api.open-meteo.com/v1/search"
    params = {
        "name":         city_name,
        "count":        1,
        "language":     "en",
        "format":       "json"
    }
    
    try:
        response = requests.get(url, params=params, timeout=10)
        data     = response.json()
        
        if "results" not in data or len(data["results"]) == 0:
            return None
        
        result = data["results"][0]
        return {
            "city":      result.get("name"),
            "latitude":  result.get("latitude"),
            "longitude": result.get("longitude"),
            "country":   result.get("country"),
            "timezone":  result.get("timezone", "Asia/Kolkata")
        }
        
    except Exception as e:
        print(f"Geocoding error: {e}")
        return None


def fetch_historical_rainfall(lat, lon, years=5):
    """
    Fetch historical daily rainfall and convert to monthly totals
    Uses last N years of data
    """
    end_year   = datetime.now().year - 1
    start_year = end_year - years + 1
    
    url    = "https://archive-api.open-meteo.com/v1/archive"
    params = {
        "latitude":   lat,
        "longitude":  lon,
        "start_date": f"{start_year}-01-01",
        "end_date":   f"{end_year}-12-31",
        "daily":      "precipitation_sum",
        "timezone":   "Asia/Kolkata"
    }
    
    try:
        response = requests.get(url, params=params, timeout=30)
        data     = response.json()
        
        if "daily" not in data:
            return None
        
        # Convert to DataFrame
        df = pd.DataFrame({
            "date":     pd.to_datetime(data["daily"]["time"]),
            "rainfall": data["daily"]["precipitation_sum"]
        })
        
        df["rainfall"] = df["rainfall"].fillna(0)
        df["month"]    = df["date"].dt.month
        df["year"]     = df["date"].dt.year
        
        # Calculate monthly averages across all years
        monthly_avg = (
            df.groupby("month")["rainfall"]
            .sum() / years
        ).reset_index()
        
        monthly_avg.columns      = ["month", "avg_rainfall_mm"]
        monthly_avg["avg_rainfall_mm"] = monthly_avg["avg_rainfall_mm"].round(2)
        
        # Return as list of 12 values
        return monthly_avg["avg_rainfall_mm"].tolist()
        
    except Exception as e:
        print(f"Rainfall API error: {e}")
        return None


def fetch_forecast_rainfall(lat, lon):
    """
    Fetch rainfall forecast for next 3 months
    using Open-Meteo forecast API
    """
    url    = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude":  lat,
        "longitude": lon,
        "daily":     "precipitation_sum",
        "timezone":  "Asia/Kolkata",
        "forecast_days": 92   # ~3 months
    }
    
    try:
        response = requests.get(url, params=params, timeout=10)
        data     = response.json()
        
        if "daily" not in data:
            return None
        
        df = pd.DataFrame({
            "date":     pd.to_datetime(data["daily"]["time"]),
            "rainfall": data["daily"]["precipitation_sum"]
        })
        
        df["rainfall"] = df["rainfall"].fillna(0)
        df["month"]    = df["date"].dt.month
        df["year"]     = df["date"].dt.year
        
        # Group by month
        monthly = df.groupby(["year", "month"])["rainfall"].sum().reset_index()
        
        return monthly.to_dict("records")
        
    except Exception as e:
        print(f"Forecast API error: {e}")
        return None


def get_complete_rainfall_data(city_name):
    """
    Main function — gets everything for a city:
    1. Coordinates
    2. Historical monthly averages
    3. Short-term forecast
    """
    # Step 1 — Get coordinates
    location = get_city_coordinates(city_name)
    if not location:
        return {
            "success": False,
            "error":   f"City '{city_name}' not found"
        }
    
    lat = location["latitude"]
    lon = location["longitude"]
    
    # Step 2 — Get historical data
    historical = fetch_historical_rainfall(lat, lon)
    if not historical:
        return {
            "success": False,
            "error":   "Could not fetch rainfall data"
        }
    
    # Step 3 — Get forecast
    forecast = fetch_forecast_rainfall(lat, lon)
    
    return {
        "success":    True,
        "location":   location,
        "historical_monthly_avg_mm": historical,
        "forecast":   forecast
    }


# Quick test
if __name__ == "__main__":
    print("Testing rainfall API for Mysuru...\n")
    
    result = get_complete_rainfall_data("Mysuru")
    
    if result["success"]:
        print(f"📍 City     : {result['location']['city']}")
        print(f"   Lat/Lon  : {result['location']['latitude']}, {result['location']['longitude']}")
        
        month_names = [
            "Jan", "Feb", "Mar", "Apr", "May", "Jun",
            "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
        ]
        
        print("\n🌧  Monthly Avg Rainfall (last 5 years):")
        for i, mm in enumerate(result["historical_monthly_avg_mm"]):
            bar = "█" * int(mm / 10)
            print(f"  {month_names[i]} : {mm:6.1f} mm  {bar}")
    else:
        print(f"❌ Error: {result['error']}")