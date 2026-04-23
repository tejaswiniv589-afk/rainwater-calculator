import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import requests
import pandas as pd
from database.db import SessionLocal, init_db
from database.models import RainfallData

# Major Indian cities with coordinates
INDIAN_CITIES = [
    {"city": "Mysuru",      "lat": 12.29, "lon": 76.63},
    {"city": "Bengaluru",   "lat": 12.97, "lon": 77.59},
    {"city": "Mumbai",      "lat": 19.07, "lon": 72.87},
    {"city": "Chennai",     "lat": 13.08, "lon": 80.27},
    {"city": "Delhi",       "lat": 28.61, "lon": 77.20},
    {"city": "Hyderabad",   "lat": 17.38, "lon": 78.48},
    {"city": "Kolkata",     "lat": 22.57, "lon": 88.36},
    {"city": "Pune",        "lat": 18.52, "lon": 73.85},
    {"city": "Jaipur",      "lat": 26.91, "lon": 75.78},
    {"city": "Ahmedabad",   "lat": 23.02, "lon": 72.57},
]


def fetch_rainfall_for_city(city_name, lat, lon, start_year=2015, end_year=2023):
    """Fetch monthly rainfall data from Open-Meteo API"""
    print(f"  Fetching data for {city_name}...")

    url = "https://archive-api.open-meteo.com/v1/archive"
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
        data = response.json()

        # Convert daily data to monthly totals
        df = pd.DataFrame({
            "date":     pd.to_datetime(data["daily"]["time"]),
            "rainfall": data["daily"]["precipitation_sum"]
        })

        df["year"]  = df["date"].dt.year
        df["month"] = df["date"].dt.month

        # Sum daily rainfall into monthly totals
        monthly = df.groupby(["year", "month"])["rainfall"].sum().reset_index()
        monthly.columns = ["year", "month", "rainfall_mm"]
        monthly["rainfall_mm"] = monthly["rainfall_mm"].fillna(0).round(2)

        return monthly

    except Exception as e:
        print(f"  ❌ Error fetching {city_name}: {e}")
        return None


def seed_database():
    """Fetch rainfall data and save to database"""
    print("🌧  Starting database seeding...")
    print("   This will fetch rainfall data for 10 Indian cities")
    print("   from 2015 to 2023 using Open-Meteo API\n")

    # Create tables first
    init_db()

    db = SessionLocal()

    try:
        # Check if data already exists
        existing = db.query(RainfallData).count()
        if existing > 0:
            print(f"✅ Database already has {existing} records. Skipping seed.")
            return

        total_records = 0

        for city_info in INDIAN_CITIES:
            monthly_data = fetch_rainfall_for_city(
                city_info["city"],
                city_info["lat"],
                city_info["lon"]
            )

            if monthly_data is None:
                continue

            # Save each month's data to database
            for _, row in monthly_data.iterrows():
                record = RainfallData(
                    city        = city_info["city"],
                    latitude    = city_info["lat"],
                    longitude   = city_info["lon"],
                    year        = int(row["year"]),
                    month       = int(row["month"]),
                    rainfall_mm = float(row["rainfall_mm"])
                )
                db.add(record)

            total_records += len(monthly_data)
            print(f"  ✅ {city_info['city']} — {len(monthly_data)} months saved")

        db.commit()
        print(f"\n🎉 Seeding complete! {total_records} total records saved.")

    except Exception as e:
        print(f"\n❌ Seeding failed: {e}")
        db.rollback()

    finally:
        db.close()


if __name__ == "__main__":
    seed_database()